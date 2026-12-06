"""Single-shot Claude Sonnet 5 baseline sends for Q3 drafts, through the Anthropic API.

Usage (from the repo root, in a shell where ANTHROPIC_API_KEY is set):
    .venv\\Scripts\\python.exe q3\\notes_2026-12-05\\sonnet5_api_baseline.py d151 [d152 ...]

Same protocol as q3/notes_2026-11-30/sonnet_baseline.py, with the API in place of `claude -p`
(user decision 2026-12-05: baseline is Sonnet 5; the Claude plan's usage limit was exhausted):
the frozen prompt file build/q3_prompts/<draft>.txt (written by `python -m tools q3 send`) is
sent byte-for-byte as ONE user message, neutral system prompt, no tools, no examples, no
follow-up. The full API response is kept as a receipt in logs/; a draft with a receipt is never
resent. The reply is stored with `python -m tools q3 record`; grading is a separate step.
"""

import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

import anthropic

ROOT = Path(__file__).resolve().parents[2]
MODEL = "claude-sonnet-5"
SYSTEM = "You are a helpful assistant."
NAME = "Claude Sonnet 5 (Anthropic API, no tools, single shot)"


def main(drafts: list[str]) -> int:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set in this shell; nothing sent, no receipt written.")
        return 2
    client = anthropic.Anthropic()
    failed = 0
    for draft in drafts:
        receipt = ROOT / "logs" / f"q3-{draft}-sonnet5-api.json"
        if receipt.exists():
            print(f"{draft}: receipt exists, not resending")
            continue
        prompt = (ROOT / "build" / "q3_prompts" / f"{draft}.txt").read_bytes().decode("utf-8")
        request = {"model": MODEL, "max_tokens": 128000, "system": SYSTEM,
                   "messages": [{"role": "user", "content": prompt}]}
        receipt.parent.mkdir(exist_ok=True)
        # claim the receipt before sending, so a crash can never lead to a silent resend
        with receipt.open("x", encoding="utf-8") as f:
            json.dump({"draft": draft, "request": request, "sent": date.today().isoformat()}, f)
        try:
            # streamed: the SDK refuses non-streaming calls with a large max_tokens
            with client.messages.stream(**request) as stream:
                msg = stream.get_final_message()
        except Exception as e:  # record any failure after the claim; never resend silently
            receipt.write_text(json.dumps({"draft": draft, "request": request,
                                           "error": str(e)}), encoding="utf-8")
            print(f"{draft}: API error, see {receipt.name}")
            failed += 1
            continue
        receipt.write_text(json.dumps({"draft": draft, "request": request,
                                       "response": msg.to_dict()}), encoding="utf-8")
        text = "".join(b.text for b in msg.content if getattr(b, "type", None) == "text")
        if msg.stop_reason != "end_turn" or not text.strip() or not msg.model.startswith(MODEL):
            print(f"{draft}: FAILED check (stop={msg.stop_reason}, model={msg.model})")
            failed += 1
            continue
        reply = receipt.with_suffix(".md")
        reply.write_text(text, encoding="utf-8")
        rec = subprocess.run([sys.executable, "-m", "tools", "q3", "record", draft,
                              "--response", str(reply), "--model", NAME,
                              "--version", msg.model, "--date", date.today().isoformat()],
                             cwd=ROOT, capture_output=True, text=True)
        ok = rec.returncode == 0
        failed += not ok
        print(f"{draft}: " + ("recorded" if ok else
                              f"RECORD FAILED: {rec.stdout[-300:]} {rec.stderr[-300:]}"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
