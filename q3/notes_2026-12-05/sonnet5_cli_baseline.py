"""Single-shot Claude Sonnet 5 baseline sends for Q3 drafts, through `claude -p`.

Usage (repo root): .venv\\Scripts\\python.exe q3\\notes_2026-12-05\\sonnet5_cli_baseline.py d152

Same protocol as q3/notes_2026-11-30/sonnet_baseline.py (no tools, no MCP servers, no session
persistence, neutral system prompt, run outside the repo so no CLAUDE.md is loaded, frozen
prompt sent byte-for-byte on stdin, one call per draft, receipt kept, never resent), with the
model pinned to claude-sonnet-5 (user decision 2026-12-05) and the output cap raised so a long
reply is not cut off. Used when the Anthropic API credit is exhausted; the API version is
sonnet5_api_baseline.py. Grading is a separate step.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL = "claude-sonnet-5"
NAME = "Claude Sonnet 5 (claude -p, no tools, single shot)"
CMD = [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--system-prompt",
       "You are a helpful assistant.", "--output-format", "json"]


def main(drafts: list[str]) -> int:
    work = Path(tempfile.mkdtemp(prefix="q3-sonnet5-"))
    env = {**os.environ, "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "128000"}
    failed = 0
    for draft in drafts:
        receipt = ROOT / "logs" / f"q3-{draft}-sonnet5-cli.json"
        if receipt.exists() or (ROOT / "logs" / f"q3-{draft}-sonnet5-api.json").exists():
            print(f"{draft}: receipt exists, not resending")
            continue
        prompt = (ROOT / "build" / "q3_prompts" / f"{draft}.txt").read_bytes()
        receipt.parent.mkdir(exist_ok=True)
        with receipt.open("x", encoding="utf-8") as f:  # claim first: never a silent resend
            json.dump({"draft": draft, "command": CMD, "sent": date.today().isoformat()}, f)
        proc = subprocess.run(CMD, input=prompt, capture_output=True, cwd=work, timeout=1800,
                              env=env)
        text = proc.stdout.decode("utf-8", errors="replace")
        receipt.write_text(json.dumps({"draft": draft, "command": CMD,
                                       "returncode": proc.returncode, "stdout": text,
                                       "stderr": proc.stderr.decode("utf-8", "replace")}),
                           encoding="utf-8")
        try:
            out = json.loads(text)
        except json.JSONDecodeError:
            print(f"{draft}: FAILED, non-JSON output (see {receipt.name})")
            failed += 1
            continue
        models = list(out.get("modelUsage", {}))
        ok = (not out.get("is_error") and out.get("num_turns") == 1
              and out.get("stop_reason") == "end_turn"
              and models == [MODEL] and out.get("result", "").strip())
        if not ok:
            print(f"{draft}: FAILED check (is_error={out.get('is_error')}, "
                  f"turns={out.get('num_turns')}, stop={out.get('stop_reason')}, "
                  f"models={models})")
            failed += 1
            continue
        reply = receipt.with_suffix(".md")
        reply.write_text(out["result"], encoding="utf-8")
        rec = subprocess.run([sys.executable, "-m", "tools", "q3", "record", draft,
                              "--response", str(reply), "--model", NAME,
                              "--version", models[0], "--date", date.today().isoformat()],
                             cwd=ROOT, capture_output=True, text=True)
        ok = rec.returncode == 0
        failed += not ok
        print(f"{draft}: " + ("recorded" if ok else
                              f"RECORD FAILED: {rec.stdout[-300:]} {rec.stderr[-300:]}"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
