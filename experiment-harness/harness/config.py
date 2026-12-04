"""Harness configuration: defaults in config/default.yaml, overridable per run."""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

HARNESS_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = HARNESS_DIR.parent
DEFAULT_CONFIG = HARNESS_DIR / "config" / "default.yaml"

ROLES = ("standin", "composer", "grader", "solver", "judge", "optimizer")
TRANSPORTS = ("batch", "direct", "cli", "fake")
MODES = ("literal", "control_native")


@dataclass(frozen=True)
class RoleConfig:
    name: str
    transport: str
    model: str
    max_tokens: int = 16000
    effort: str | None = None
    system_file: str | None = None


@dataclass
class HarnessConfig:
    n: int
    threshold: int
    max_rounds: int
    gate_retries: int
    modes: list[str]
    run_control: bool
    paths: dict[str, Any]
    roles: dict[str, RoleConfig]
    transport: dict[str, Any]
    raw: dict[str, Any] = field(repr=False, default_factory=dict)

    def path(self, key: str) -> Path:
        return REPO_ROOT / self.paths[key]

    def system_prompt(self, role: str) -> str | None:
        rc = self.roles[role]
        if not rc.system_file:
            return None
        return (self.path("prompts") / rc.system_file).read_text("utf-8").strip()


def _merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(path: Path | None = None, overrides: dict | None = None) -> HarnessConfig:
    raw = yaml.safe_load(DEFAULT_CONFIG.read_text("utf-8"))
    if path is not None and Path(path).resolve() != DEFAULT_CONFIG:
        raw = _merge(raw, yaml.safe_load(Path(path).read_text("utf-8")) or {})
    if overrides:
        raw = _merge(raw, overrides)
    return from_dict(raw)


def from_dict(raw: dict) -> HarnessConfig:
    roles = {}
    for name in ROLES:
        r = raw["roles"][name]
        rc = RoleConfig(name=name, transport=r["transport"], model=r["model"],
                        max_tokens=int(r.get("max_tokens", 16000)), effort=r.get("effort"),
                        system_file=r.get("system_file"))
        if rc.transport not in TRANSPORTS:
            raise ValueError(f"role {name}: unknown transport {rc.transport!r}")
        roles[name] = rc
    cfg = HarnessConfig(
        n=int(raw["n"]), threshold=int(raw["threshold"]), max_rounds=int(raw["max_rounds"]),
        gate_retries=int(raw["gate_retries"]), modes=list(raw["modes"]),
        run_control=bool(raw["run_control"]), paths=dict(raw["paths"]), roles=roles,
        transport=dict(raw["transport"]), raw=raw,
    )
    if not 1 <= cfg.threshold <= cfg.n:
        raise ValueError("threshold must be between 1 and n")
    if cfg.max_rounds < 1 or cfg.gate_retries < 0:
        raise ValueError("max_rounds must be >= 1 and gate_retries >= 0")
    bad = [m for m in cfg.modes if m not in MODES]
    if bad or not cfg.modes:
        raise ValueError(f"modes must be a non-empty subset of {MODES}")
    return cfg
