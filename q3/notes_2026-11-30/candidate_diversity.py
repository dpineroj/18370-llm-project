"""Run the official diversity prompt on accepted Q2 questions plus candidate drafts.

Usage (repo root): python q3/notes_2026-11-30/candidate_diversity.py <workdir> <report.md> dNNN ...
Accepted records come first in submission order, then the candidates in the order given. The
report records the model's full reply plus a map from each candidate's number to its draft, and
the script prints the candidates the grader placed in near-duplicate clusters.
"""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

work, report = Path(sys.argv[1]), ROOT / sys.argv[2]
paths = RepoPaths(ROOT, "q2")
accepted = sorted(q2.scan(paths).accepted(), key=lambda r: r.meta["submission_id"])


class _Rendered:
    """A not-yet-emitted generator, screened by its seed-42 question text."""

    def __init__(self, name):
        from tools import gen

        self.path = Path(name)
        self._q = gen.load(paths, name).render(42)[0]

    def text(self, title):
        assert title == "Question"
        return self._q


class _Text:
    """A draft question text (screened before a generator is written)."""

    def __init__(self, name, body):
        self.path = Path(name)
        self._q = body

    def text(self, title):
        assert title == "Question"
        return self._q


cands = []
for d in sys.argv[3:]:
    if d.startswith("gen:"):
        cands.append(_Rendered(d[4:]))
    elif d.startswith("file:"):
        blocks = Path(d[5:]).read_text(encoding="utf-8").split("\n---\n")
        for block in blocks:
            name, body = block.strip().split("\n", 1)
            cands.append(_Text(name.strip(), body.strip()))
    else:
        cands.append(q2._load(paths, d))
records = accepted + cands
text = q2.diversity_input(paths, records)
first = len(accepted) + 1
numbers = {
    first + i: (c.path.stem if c.path.suffix == ".md" else str(c.path)) for i, c in enumerate(cands)
}
work.mkdir(parents=True, exist_ok=True)
cmd = [
    shutil.which("claude") or "claude",
    "-p",
    "--model",
    "opus",
    "--tools",
    "",
    "--strict-mcp-config",
    "--no-session-persistence",
    "--system-prompt",
    "You are a helpful assistant.",
    "--output-format",
    "json",
]
proc = subprocess.run(cmd, input=text.encode("utf-8"), capture_output=True, cwd=work, timeout=3000)
out = json.loads(proc.stdout.decode("utf-8", "replace"))
assert out.get("num_turns") == 1 and not out.get("is_error"), out.get("subtype")
reply = out["result"]
flagged = set()
section = reply.split("NEAR-DUPLICATE CLUSTERS", 1)[-1]
# Stop at the advice section: it cites question numbers that are not cluster members.
section = section.split("WHAT TO ADD", 1)[0]
for line in section.splitlines():
    head = re.split(r"\s[-—–]\s|:\s", line.strip(), maxsplit=1)[0]
    ids = [int(x) for x in re.findall(r"\d+", head)]
    flagged |= {numbers[i] for i in ids if i in numbers}
report.write_text(
    f"# Candidate diversity screen\n\nModel: {list(out['modelUsage'])[0]} (fresh claude -p, no "
    f"tools, one turn), 2026-11-30. N = {len(records)}: {len(accepted)} accepted Q2 questions "
    f"(numbers 1-{len(accepted)}) plus candidates {first}-{len(records)}:\n\n"
    + "\n".join(f"- {n}: {d}" for n, d in numbers.items())
    + f"\n\nCandidates placed in near-duplicate clusters: {sorted(flagged) or 'none'}\n\n"
    f"## Reply\n\n{reply}\n",
    encoding="utf-8",
    newline="\n",
)
print("VERDICT line:", next((ln for ln in reply.splitlines() if ln.startswith("VERDICT")), "?"))
for ln in reply.splitlines():
    if re.match(r"\s*R[36] ", ln):
        print(ln.strip())
print("flagged candidates:", sorted(flagged))
