"""Single-shot Chat Completions transport and durable per-item receipts."""

import http.client
import json
import os
import re
import urllib.error
import urllib.request
from datetime import UTC, datetime

import yaml

from tools import q2


def model_id(paths):
    cfg = yaml.safe_load((paths.root / "config" / f"{paths.section}.yaml").read_text("utf-8"))
    model = cfg.get("api_model", "")
    if paths.section == "q3" and model not in {"gpt-6.2-sol", "gpt-6.2-astra"}:
        raise ValueError("Q3 requires a configured Sol-class or stronger proxy")
    if model not in {"gpt-6.2-sol", "gpt-6.2-astra"} and not re.fullmatch(
        r"[\w.-]+-\d{4}-\d{2}-\d{2}", model
    ):
        raise ValueError("configure a dated api_model snapshot")
    return model


def baseline_versions(paths):
    """Model versions accepted as the single-shot baseline: api_model plus baseline_versions.

    Q3 baselines can also be run outside this API runner (user decision 2026-11-30: Claude
    Sonnet via `claude -p`), so acceptance checks membership in this configured set.
    """
    cfg = yaml.safe_load((paths.root / "config" / f"{paths.section}.yaml").read_text("utf-8"))
    extra = cfg.get("baseline_versions") or []
    if not isinstance(extra, list) or not all(isinstance(v, str) and v for v in extra):
        raise ValueError("baseline_versions must be a list of model version strings")
    return {model_id(paths), *extra}


def served_by(requested, returned):
    """True if the API's reported model is the requested one or its dated snapshot.

    An alias such as ``gpt-6.2-sol`` may be reported as ``gpt-6.2-sol-2026-09-30``;
    the returned id is what gets recorded as the version.
    """
    if not isinstance(returned, str):
        return False
    return returned == requested or bool(
        re.fullmatch(re.escape(requested) + r"-\d{4}-\d{2}-\d{2}", returned)
    )


def post(payload, key):
    request = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        try:
            return json.load(response)
        except (OSError, http.client.HTTPException) as exc:
            raise ValueError(f"received an incomplete HTTP response: {exc}") from exc


def save(receipt, event):
    temp = receipt.with_suffix(".tmp")
    temp.write_text(json.dumps(event), encoding="utf-8", newline="\n")
    temp.replace(receipt)


def run(paths, draft):
    model = model_id(paths)
    key = os.environ.get("OPENAI_API_KEY")
    rec = q2._load(paths, draft)
    folder = paths.root / "logs"
    folder.mkdir(exist_ok=True)
    receipt = folder / f"{paths.section}-{draft}.json"
    if receipt.exists():
        event = json.loads(receipt.read_text("utf-8"))
        if "response" not in event and not event.get("retryable"):
            raise ValueError("previous attempt cannot be retried; inspect the single-shot receipt")
        if event["request"]["messages"][0]["content"] != rec.text("Question"):
            raise ValueError("frozen prompt changed")
    else:
        if not key:
            raise ValueError("OPENAI_API_KEY is required")
        if rec.meta["status"] != "draft":
            raise ValueError("run-api needs an unsent draft")
        prompt = q2.freeze_prompt(paths, draft).read_text("utf-8")
        payload = {"model": model, "messages": [{"role": "user", "content": prompt}]}
        cfg = yaml.safe_load((paths.root / "config" / f"{paths.section}.yaml").read_text("utf-8"))
        if "api_temperature" in cfg:
            payload["temperature"] = cfg["api_temperature"]
        if "api_reasoning_effort" in cfg:
            payload["reasoning_effort"] = cfg["api_reasoning_effort"]
        event = {
            "section": paths.section,
            "draft": draft,
            "request": payload,
            "time": datetime.now(UTC).isoformat(),
        }
        with receipt.open("x", encoding="utf-8", newline="\n") as out:
            json.dump(event, out)
    if "response" not in event:
        if not key:
            raise ValueError("OPENAI_API_KEY is required")
        if event["request"]["model"] != model:
            raise ValueError("configured model changed since the first attempt")
        errors = event.setdefault("transport_errors", [])
        if errors:
            # Exclusive claim also prevents concurrent invocations from both retrying.
            with receipt.with_suffix(".retry").open("x"):
                pass
        try:
            event["response"] = post(event["request"], key)
        except (OSError, http.client.HTTPException, ValueError) as exc:
            errors.append({"type": type(exc).__name__, "detail": str(exc)})
            event["retryable"] = (
                len(errors) == 1
                and isinstance(exc, OSError)
                and not isinstance(exc, urllib.error.HTTPError)
            )
            if isinstance(exc, http.client.RemoteDisconnected):
                event["retryable"] = len(errors) == 1
            save(receipt, event)
            raise ValueError(f"transport failed; see {receipt}") from exc
        event["retryable"] = False
        save(receipt, event)
    log = folder / "api_calls.jsonl"
    line = json.dumps(event, ensure_ascii=True)
    if not log.exists() or line not in log.read_text("utf-8").splitlines():
        with log.open("a", encoding="utf-8", newline="\n") as out:
            out.write(line + "\n")
    rec = q2._load(paths, draft)
    response = event["response"]
    if not served_by(model, response.get("model")) or event["request"]["messages"][0][
        "content"
    ] != rec.text("Question"):
        raise ValueError("model snapshot or frozen prompt mismatch")
    choice = response["choices"][0]
    reason = choice["finish_reason"]
    if rec.meta["status"] in ("answered", "accepted", "rejected"):
        return
    if rec.meta["status"] != "sent":
        raise ValueError("expected a frozen prompt")
    raw = choice["message"].get("content") or ""
    if reason == "stop" and not raw.strip():
        raise ValueError("empty model response")
    q2.store_response(
        paths,
        rec,
        raw,
        model,
        response["model"],
        event["time"][:10],
        rejection=None if reason == "stop" else f"finish_reason={reason}",
        effort=event["request"].get("reasoning_effort"),
    )
    if reason != "stop":
        raise ValueError(f"rejected incomplete response: {reason}")
