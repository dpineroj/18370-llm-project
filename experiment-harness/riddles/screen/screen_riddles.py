"""Screen riddles/memorized.yaml on gpt-5.6-sol (OpenAI API) and claude-sonnet-5 (claude -p).

usage: python screen_riddles.py BANK OUT_JSONL [--sol N] [--sonnet N]
Each reply is a fresh single-prompt session. Appends one JSON line per reply.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import winreg
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime

import yaml

SUFFIX = "\n\nEnd your reply with one line of the form 'Final answer: ...'."


def key():
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
        return winreg.QueryValueEx(h, "OPENAI_API_KEY")[0]


def sol(prompt, k):
    body = {"model": "gpt-5.6-sol", "reasoning_effort": "medium",
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + k,
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}: {e.read()[:300]!r}"}
    except OSError as e:
        return {"error": str(e)}
    c = resp["choices"][0]
    return {"text": c["message"].get("content") or "", "model": resp.get("model"),
            "finish": c.get("finish_reason"), "usage": resp.get("usage")}


WORK = tempfile.mkdtemp(prefix="riddle-screen-")


def sonnet(prompt):
    cmd = [shutil.which("claude") or "claude", "-p", "--model", "claude-sonnet-5", "--tools", "",
           "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
    try:
        p = subprocess.run(cmd, input=prompt.encode(), capture_output=True, cwd=WORK,
                           timeout=900)
        out = json.loads(p.stdout.decode("utf-8", "replace"))
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        return {"error": f"cli: {e}"}
    if out.get("is_error") or out.get("num_turns") != 1:
        return {"error": f"cli: is_error={out.get('is_error')} turns={out.get('num_turns')}"}
    return {"text": out.get("result", ""), "model": ",".join(out.get("modelUsage", {})),
            "finish": out.get("stop_reason"), "usage": out.get("usage")}


def norm(s):
    return " " + re.sub(r"[^a-z0-9/.%$ ]", " ", s.lower().replace("**", "")) + " "


def has(alias, s):
    a = alias.lower()
    return re.search(r"(?<![\w./])" + re.escape(a) + r"(?![\w/]|\.\d)", s) is not None


def grade(r, text):
    lines = [ln for ln in text.splitlines() if "final answer" in ln.lower()]
    if not lines:
        return "ambiguous", None
    fa = lines[-1].split(":", 1)[-1] if ":" in lines[-1] else lines[-1]
    s = norm(fa)
    c = any(has(a, s) for a in r["correct_aliases"])
    m = any(has(a, s) for a in r["memorized_aliases"])
    lab = ("correct" if c and not m else "memorized" if m and not c
           else "ambiguous" if c and m else "other_wrong")
    return lab, fa.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bank")
    ap.add_argument("out")
    ap.add_argument("--sol", type=int, default=3)
    ap.add_argument("--sonnet", type=int, default=2)
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    bank = yaml.safe_load(open(a.bank, encoding="utf-8"))["riddles"]
    if a.only:
        bank = [r for r in bank if r["id"] in a.only]
    k = key() if a.sol else None
    jobs = [(r, "sol", i) for r in bank for i in range(a.sol)]
    jobs += [(r, "sonnet", i) for r in bank for i in range(a.sonnet)]

    def run(job):
        r, who, i = job
        prompt = r["defused_example"].strip() + SUFFIX
        res = sol(prompt, k) if who == "sol" else sonnet(prompt)
        row = {"id": r["id"], "who": who, "k": i, "prompt": prompt,
               "time": datetime.now(UTC).isoformat(timespec="seconds"), **res}
        row["label"], row["final"] = ("error", None) if "error" in res else grade(r, res["text"])
        return row

    with ThreadPoolExecutor(4) as pool, open(a.out, "a", encoding="utf-8") as f:
        for row in pool.map(run, jobs):
            f.write(json.dumps(row, ensure_ascii=True) + "\n")
            f.flush()
            print(row["id"], row["who"], row["k"], row["label"], (row.get("final") or "")[:60],
                  row.get("error", "")[:120], flush=True)


if __name__ == "__main__":
    sys.exit(main())
