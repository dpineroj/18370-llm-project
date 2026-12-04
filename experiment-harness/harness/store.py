"""Append-only records for one harness instance: every call, every event, one summary."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from harness.llm import Reply, Request


def now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


class InstanceStore:
    """runs/<run_id>/<instance_id>/{instance.json, calls.jsonl, events.jsonl, summary.json}."""

    def __init__(self, runs_dir: Path, run_id: str, instance_id: str):
        self.dir = Path(runs_dir) / run_id / instance_id
        if (self.dir / "summary.json").exists():
            raise FileExistsError(f"{self.dir} already finished; use a new run id")
        if (self.dir / "calls.jsonl").exists():
            raise FileExistsError(f"{self.dir} has earlier calls; use a new run id so nothing "
                                  "is silently re-run")
        self.dir.mkdir(parents=True, exist_ok=True)
        self.run_id = run_id
        self.instance_id = instance_id

    def _append(self, name: str, obj: dict) -> None:
        with (self.dir / name).open("a", encoding="utf-8") as f:
            f.write(json.dumps(obj, ensure_ascii=False) + "\n")

    def write_json(self, name: str, obj: dict) -> None:
        (self.dir / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n",
                                     encoding="utf-8")

    def log_calls(self, tag: str, requests: list[Request], replies: dict[str, Reply]) -> None:
        for req in requests:
            self._append("calls.jsonl", {"ts": now(), "tag": tag, "request": req.log(),
                                         "reply": replies[req.custom_id].log()})

    def event(self, kind: str, **data) -> None:
        self._append("events.jsonl", {"ts": now(), "kind": kind, **data})


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text("utf-8").splitlines() if line.strip()]
