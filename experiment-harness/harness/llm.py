"""Model transports: Anthropic batch, Anthropic direct, `claude -p`, and a scripted fake.

Every transport takes a list of Requests and returns {custom_id: Reply}. Failures never raise
out of run(): they come back as Replies with ok=False, so every attempt can be logged.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from typing import Any

from harness.config import HarnessConfig

CUSTOM_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
FALLBACK_BETA = "server-side-fallback-2026-07-01"
FALLBACK_MODELS = {"claude-opus-5-5", "claude-opus-5", "claude-sonnet-5-5",
                   "claude-fable-5-2", "claude-fable-5-1"}


@dataclass
class Request:
    custom_id: str
    role: str
    model: str
    user: str
    system: str | None = None
    max_tokens: int = 16000
    effort: str | None = None
    schema: dict | None = None          # JSON schema for a structured reply
    meta: dict = field(default_factory=dict)  # context for logging and the fake transport

    def __post_init__(self):
        if not CUSTOM_ID.match(self.custom_id):
            raise ValueError(f"bad custom_id {self.custom_id!r}")

    def log(self) -> dict:
        return asdict(self)


@dataclass
class Reply:
    custom_id: str
    ok: bool
    text: str = ""
    model: str | None = None            # the model the transport reports, not the one requested
    stop_reason: str | None = None
    usage: dict | None = None
    error: str | None = None
    meta: dict = field(default_factory=dict)

    def log(self) -> dict:
        return asdict(self)


def _text_of(content: list) -> str:
    return "".join(b.text for b in content if getattr(b, "type", None) == "text")


def _params(req: Request) -> dict:
    params: dict[str, Any] = {
        "model": req.model, "max_tokens": req.max_tokens,
        "messages": [{"role": "user", "content": req.user}],
    }
    if req.system:
        params["system"] = req.system
    oc: dict[str, Any] = {}
    if req.effort:
        oc["effort"] = req.effort
    if req.schema:
        oc["format"] = {"type": "json_schema", "schema": req.schema}
    if oc:
        params["output_config"] = oc
    return params


def _from_message(cid: str, msg: Any, transport: str, extra: dict | None = None) -> Reply:
    data = msg.to_dict()
    usage = data.get("usage") or {}
    meta = {"transport": transport, **(extra or {})}
    meta["fallback_ran"] = any(
        (it or {}).get("type") == "fallback_message" for it in usage.get("iterations") or []
    )
    if msg.stop_reason == "refusal":
        return Reply(cid, False, _text_of(msg.content), msg.model, msg.stop_reason, usage,
                     f"refusal: {data.get('stop_details')}", meta)
    if msg.stop_reason == "max_tokens":
        return Reply(cid, False, _text_of(msg.content), msg.model, msg.stop_reason, usage,
                     "hit max_tokens", meta)
    return Reply(cid, True, _text_of(msg.content), msg.model, msg.stop_reason, usage, None, meta)


def _client():
    try:
        import anthropic
    except ImportError as exc:  # pragma: no cover - depends on the environment
        raise RuntimeError("the anthropic package is needed for batch/direct transports: "
                           "pip install -r experiment-harness/requirements.txt") from exc
    return anthropic, anthropic.Anthropic()


class DirectBackend:
    """Anthropic Messages API, one request per call, run concurrently."""

    def __init__(self, concurrency: int = 4, fallbacks: str | None = "default"):
        self.concurrency = concurrency
        self.fallbacks = fallbacks

    def _one(self, sdk, client, req: Request) -> Reply:
        params = _params(req)
        try:
            if self.fallbacks and req.model in FALLBACK_MODELS:
                msg = client.beta.messages.create(betas=[FALLBACK_BETA],
                                                  fallbacks=self.fallbacks, **params)
            else:
                msg = client.messages.create(**params)
        except sdk.APIStatusError as e:
            return Reply(req.custom_id, False, error=f"HTTP {e.status_code}: {e.message}",
                         meta={"transport": "direct"})
        except sdk.APIConnectionError as e:
            return Reply(req.custom_id, False, error=f"connection: {e}",
                         meta={"transport": "direct"})
        return _from_message(req.custom_id, msg, "direct")

    def run(self, requests: list[Request]) -> dict[str, Reply]:
        if not requests:
            return {}
        sdk, client = _client()
        with ThreadPoolExecutor(self.concurrency) as pool:
            replies = list(pool.map(lambda r: self._one(sdk, client, r), requests))
        return {r.custom_id: r for r in replies}


class BatchBackend:
    """Anthropic Message Batches API: submit, poll until ended, collect by custom_id."""

    def __init__(self, poll_seconds: float = 30, timeout_seconds: float = 86400,
                 sleep: Callable[[float], None] = time.sleep):
        self.poll_seconds = poll_seconds
        self.timeout_seconds = timeout_seconds
        self.sleep = sleep

    def run(self, requests: list[Request]) -> dict[str, Reply]:
        if not requests:
            return {}
        sdk, client = _client()
        try:
            batch = client.messages.batches.create(requests=[
                {"custom_id": r.custom_id, "params": _params(r)} for r in requests
            ])
        except (sdk.APIStatusError, sdk.APIConnectionError) as e:
            return {r.custom_id: Reply(r.custom_id, False, error=f"batch create failed: {e}",
                                       meta={"transport": "batch"}) for r in requests}
        meta = {"transport": "batch", "batch_id": batch.id}
        start = time.monotonic()
        while batch.processing_status != "ended":
            if time.monotonic() - start > self.timeout_seconds:
                client.messages.batches.cancel(batch.id)
                break
            self.sleep(self.poll_seconds)
            batch = client.messages.batches.retrieve(batch.id)
        out: dict[str, Reply] = {}
        if batch.processing_status == "ended":
            for res in client.messages.batches.results(batch.id):
                kind = res.result.type
                if kind == "succeeded":
                    out[res.custom_id] = _from_message(res.custom_id, res.result.message,
                                                       "batch", meta)
                else:
                    detail = getattr(res.result, "error", None)
                    out[res.custom_id] = Reply(res.custom_id, False, error=f"{kind}: {detail}",
                                               meta=meta)
        for r in requests:
            out.setdefault(r.custom_id, Reply(r.custom_id, False, error="no result (timeout)",
                                              meta=meta))
        return out


class CliBackend:
    """`claude -p`: no tools, no MCP servers, no session persistence, run outside the repo."""

    def __init__(self, concurrency: int = 2, timeout_seconds: float = 1500):
        self.concurrency = concurrency
        self.timeout_seconds = timeout_seconds
        self.workdir = tempfile.mkdtemp(prefix="harness-cli-")

    def _one(self, req: Request) -> Reply:
        prompt = req.user
        if req.schema:
            prompt += ("\n\nReply with only a JSON object that matches this JSON schema, with no "
                       "other text:\n" + json.dumps(req.schema))
        cmd = [shutil.which("claude") or "claude", "-p", "--model", req.model, "--tools", "",
               "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
        if req.system:
            cmd += ["--system-prompt", req.system]
        meta = {"transport": "cli", "effort_ignored": req.effort}
        try:
            proc = subprocess.run(cmd, input=prompt.encode("utf-8"), capture_output=True,
                                  cwd=self.workdir, timeout=self.timeout_seconds)
        except (OSError, subprocess.TimeoutExpired) as e:
            return Reply(req.custom_id, False, error=f"cli: {e}", meta=meta)
        try:
            out = json.loads(proc.stdout.decode("utf-8", "replace"))
        except json.JSONDecodeError:
            return Reply(req.custom_id, False,
                         error=f"cli non-JSON output, rc={proc.returncode}: "
                               f"{proc.stderr.decode('utf-8', 'replace')[-300:]}", meta=meta)
        models = list(out.get("modelUsage", {}))
        ok = (not out.get("is_error") and out.get("num_turns") == 1
              and bool(str(out.get("result", "")).strip()))
        return Reply(req.custom_id, ok, out.get("result", ""), ",".join(models) or None,
                     out.get("stop_reason"), out.get("usage"),
                     None if ok else f"cli check failed: is_error={out.get('is_error')}, "
                                     f"turns={out.get('num_turns')}", meta)

    def run(self, requests: list[Request]) -> dict[str, Reply]:
        with ThreadPoolExecutor(self.concurrency) as pool:
            replies = list(pool.map(self._one, requests))
        return {r.custom_id: r for r in replies}


class FakeBackend:
    """Scripted transport: handler(request) returns the reply text, or a Reply."""

    def __init__(self, handler: Callable[[Request], str | Reply]):
        self.handler = handler

    def run(self, requests: list[Request]) -> dict[str, Reply]:
        out = {}
        for r in requests:
            res = self.handler(r)
            if isinstance(res, str):
                res = Reply(r.custom_id, True, res, model=f"fake:{r.model}",
                            stop_reason="end_turn", meta={"transport": "fake"})
            out[r.custom_id] = res
        return out


class Router:
    """Sends each role's requests through the transport its config names."""

    def __init__(self, cfg: HarnessConfig, fake_handler: Callable | None = None):
        self.cfg = cfg
        self.fake_handler = fake_handler
        self._backends: dict[str, Any] = {}

    def backend(self, transport: str):
        if transport not in self._backends:
            t = self.cfg.transport
            if transport == "direct":
                b = DirectBackend(int(t.get("concurrency", 4)), t.get("fallbacks"))
            elif transport == "batch":
                b = BatchBackend(float(t.get("batch_poll_seconds", 30)),
                                 float(t.get("batch_timeout_seconds", 86400)))
            elif transport == "cli":
                b = CliBackend(int(t.get("concurrency", 4)),
                               float(t.get("cli_timeout_seconds", 1500)))
            elif transport == "fake":
                if self.fake_handler is None:
                    raise ValueError("fake transport needs a handler")
                b = FakeBackend(self.fake_handler)
            else:
                raise ValueError(transport)
            self._backends[transport] = b
        return self._backends[transport]

    def run(self, role: str, requests: list[Request]) -> dict[str, Reply]:
        replies = self.backend(self.cfg.roles[role].transport).run(requests)
        missing = [r.custom_id for r in requests if r.custom_id not in replies]
        for cid in missing:
            replies[cid] = Reply(cid, False, error="transport returned no reply")
        return replies
