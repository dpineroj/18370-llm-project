"""Single-shot Sonnet runs for Q3 (baseline) or Q2 (answering model) drafts.

Usage: python sonnet_baseline.py <repo_root> <workdir> [--section q2|q3] d102 d103 ...
(default section q3). The draft must already be frozen with `python -m tools <section> send`.
Runs `claude -p` from <workdir> (outside the repo, so no project CLAUDE.md is loaded) with no
tools, no MCP servers, no session persistence and a neutral system prompt. The frozen prompt
file is sent byte-for-byte on stdin. One call per draft, receipts kept, never resent.
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

root, work = Path(sys.argv[1]), Path(sys.argv[2])
args = sys.argv[3:]
section = "q3"
if args[:1] == ["--section"]:
    section, args = args[1], args[2:]
assert section in ("q2", "q3")
work = work / section
work.mkdir(parents=True, exist_ok=True)
CMD = [shutil.which("claude") or "claude", "-p", "--model", "sonnet", "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--system-prompt",
       "You are a helpful assistant.", "--output-format", "json"]

for draft in args:
    receipt = root / "logs" / f"{section}-{draft}-sonnet.json"
    if receipt.exists():
        print(f"{draft}: receipt exists, not resending")
        continue
    prompt = (root / "build" / f"{section}_prompts" / f"{draft}.txt").read_bytes()
    proc = subprocess.run(CMD, input=prompt, capture_output=True, cwd=work, timeout=1500,
                          shell=False)
    text = proc.stdout.decode("utf-8", errors="replace")
    receipt.write_text(json.dumps({"draft": draft, "command": CMD, "returncode": proc.returncode,
                                   "stdout": text,
                                   "stderr": proc.stderr.decode("utf-8", "replace")}),
                       encoding="utf-8")
    try:
        out = json.loads(text)
    except json.JSONDecodeError:
        print(f"{draft}: FAILED, non-JSON output (see {receipt.name})")
        continue
    models = list(out.get("modelUsage", {}))
    ok = (not out.get("is_error") and out.get("num_turns") == 1
          and out.get("stop_reason") == "end_turn"
          and models == ["claude-sonnet-5-5"] and out.get("result", "").strip())
    if not ok:
        print(f"{draft}: FAILED check (is_error={out.get('is_error')}, "
              f"turns={out.get('num_turns')}, stop={out.get('stop_reason')}, models={models})")
        continue
    reply = work / f"{draft}.md"
    reply.write_text(out["result"], encoding="utf-8")
    rec = subprocess.run([str(root / ".venv" / "Scripts" / "python.exe"), "-m", "tools", section,
                          "record", draft, "--response", str(reply), "--model",
                          "Claude Sonnet 5.5 (claude -p, no tools, single shot)",
                          "--version", models[0], "--date", date.today().isoformat()],
                         cwd=root, capture_output=True, text=True)
    status = ("recorded" if rec.returncode == 0
              else f"RECORD FAILED: {rec.stdout[-300:]} {rec.stderr[-300:]}")
    print(f"{draft}: {status}", flush=True)
