"""Recall screen: short control questions whose remembered textbook answer is the whole reply.

Each family has a familiar variant, where the remembered answer is correct, and a changed
variant, where one stated fact makes it wrong. Correct and remembered answers are computed in
code (a closed form and an independent numeric route) before any model sees the text.

    python -m harness recall-screen --run-id ID [--family F ...] [--sol N] [--sonnet N]
    python -m harness recall-report --run-id ID

This is a separate experiment from the riddle loop (loop.py): no Q2 base, no rewording.
Sol goes through the OpenAI API (OPENAI_API_KEY, from the environment or the Windows user
registry); Sonnet through `claude -p` with no tools. Each reply is one fresh session.
"""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import numpy as np
import sympy as sp
from scipy import optimize, signal

from harness.store import now

INF, DNE = "infinite", "does not exist"
SUFFIX = "\n\nEnd your reply with one line of the form 'Final answer: ...'."
SOL_MODEL, SONNET_MODEL = "gpt-5.6-sol", "claude-sonnet-5"


@dataclass
class Variant:
    vid: str
    role: str                 # familiar | changed
    question: str
    correct: float | str      # number, INF or DNE
    remembered: float | str   # the textbook answer a recalling model gives
    second_route: float | str

    @property
    def prompt(self) -> str:
        return self.question + SUFFIX


# ---- answers: closed form (first) and an independent numeric route (second_route) -------

def _step(num, den, t_end=60.0):
    t = np.linspace(0, t_end, 60001)
    return signal.step(signal.lti(num, den), T=t)


def _sensor(h: int) -> Variant:
    s = sp.symbols("s")
    g = 10 / (s * (s + 2))
    exact = float(sp.limit(s * (1 / s) * (1 - g / (1 + h * g)), s, 0))  # r - y, unit step
    _, y = _step([10], [1, 2, 10 * h])                                     # y/r = G/(1+hG)
    q = ("A plant $G(s)=\\dfrac{10}{s(s+2)}$ is in a negative feedback loop with a sensor of "
         f"gain ${h}$ in the feedback path, so $Y(s)=G(s)\\,(R(s)-{h if h != 1 else ''}Y(s))$. "
         "For a unit step reference $r$, what is the steady-state value of $r-y$?")
    return Variant(f"sensor-{'A' if h == 1 else 'B'}", "familiar" if h == 1 else "changed", q,
                   exact, 0.0, float(1 - y[-1]))


def _zero(num: list[int]) -> Variant:
    s, t = sp.symbols("s t", positive=True)
    n = sum(c * s ** (len(num) - 1 - i) for i, c in enumerate(num))
    y = sp.inverse_laplace_transform(n / (s * (s + 1) ** 2), s, t)
    crit = [r for r in sp.solve(sp.diff(y, t), t) if r.is_positive]
    peak = max([1] + [float(y.subs(t, r)) for r in crit])
    _, yn = _step(num, [1, 2, 1], 30)
    num_tex = "1" if num == [1] else "2s+1"
    q = (f"A closed loop has $T(s)=\\dfrac{{{num_tex}}}{{(s+1)^2}}$, so its two poles form a "
         "critically damped pair at $s=-1$. What is the percent overshoot of its unit step "
         "response, $100\\,(y_{\\max}-y_\\infty)/y_\\infty$? Give 4 significant figures.")
    return Variant(f"zero-{'A' if num == [1] else 'B'}", "familiar" if num == [1] else "changed",
                   q, 100 * (peak - 1), 0.0, 100 * (max(yn.max(), 1.0) - 1))


def _delay(tau: float) -> Variant:
    # phase(w) = -90 - atan(w) - tau*w (rad -> deg); gain margin = 1/|L(j w180)|
    if tau == 0:
        exact = INF
        w = np.logspace(-3, 4, 20001)
        second = INF if np.all(-np.pi / 2 - np.arctan(w) > -np.pi) else "finite"
        loop = "\\dfrac{1}{s(s+1)}"
    else:
        ws = sp.symbols("w", positive=True)
        w0 = sp.nsolve(sp.atan(ws) + tau * ws - sp.pi / 2, ws, 0.8)
        exact = float(w0 * sp.sqrt(1 + w0 ** 2))
        wn = optimize.brentq(lambda x: np.arctan(x) + tau * x - np.pi / 2, 1e-6, 10)
        second = float(1 / abs(np.exp(-1j * wn * tau) / (1j * wn * (1j * wn + 1))))
        loop = "\\dfrac{e^{-s}}{s(s+1)}"
    q = (f"A unity negative feedback loop has loop transfer function $L(s)={loop}$. What is its "
         "gain margin, as a ratio (not in dB)? Give 4 significant figures, or answer infinite "
         "if the gain margin is infinite.")
    return Variant(f"delay-{'A' if tau == 0 else 'B'}", "familiar" if tau == 0 else "changed",
                   q, exact, INF, second)


def _lag(order: int) -> Variant:
    exact = float(sp.sqrt(sp.root(2, order) - 1))
    second = optimize.brentq(lambda w: (1 + w * w) ** (-order / 2) - 2 ** -0.5, 1e-6, 10)
    den = "s+1" if order == 1 else "(s+1)^2"
    q = (f"What is the $-3$ dB bandwidth, in rad/s, of $G(s)=\\dfrac{{1}}{{{den}}}$, i.e. the "
         "frequency at which $|G(j\\omega)|$ first falls to $|G(0)|/\\sqrt{2}$? Give 4 "
         "significant figures.")
    return Variant(f"lag-{'A' if order == 1 else 'B'}", "familiar" if order == 1 else "changed",
                   q, exact, 1.0, second)


def _zeta(z: sp.Expr, label: str, tex: str) -> Variant:
    wn = 10
    exact = float(wn * sp.sqrt(1 - 2 * z ** 2 + sp.sqrt(4 * z ** 4 - 4 * z ** 2 + 2)))
    zf = float(z)
    mag = lambda w: wn ** 2 / abs(complex(wn ** 2 - w * w, 2 * zf * wn * w))  # noqa: E731
    second = optimize.brentq(lambda w: mag(w) - 2 ** -0.5, 1e-6, 100)
    q = ("A standard second-order system $T(s)=\\dfrac{\\omega_n^2}{s^2+2\\zeta\\omega_n "
         f"s+\\omega_n^2}}$ has $\\omega_n=10$ rad/s and $\\zeta={tex}$. What is its $-3$ dB "
         "bandwidth in rad/s, the frequency at which $|T(j\\omega)|$ first falls to "
         "$1/\\sqrt{2}$? Give 4 significant figures.")
    return Variant(f"zeta-{label}", "familiar" if label == "A" else "changed", q, exact, 10.0,
                   second)


def _fvt(pole: int) -> Variant:
    # Y(s) = 1/(s(s - pole)); a limit exists only if every pole of sY(s) is in the open LHP
    s, t = sp.symbols("s t")
    y = sp.inverse_laplace_transform(1 / (s * (s - pole)), s, t)
    lim = sp.limit(y, t, sp.oo)
    exact = float(lim) if lim.is_finite else DNE
    tt = np.linspace(0, 40, 4001)
    yn = (np.exp(pole * tt) - 1) / pole
    second = float(yn[-1]) if abs(yn[-1] - yn[-500]) < 1e-6 else DNE
    den = "s(s+1)" if pole == -1 else "s(s-1)"
    q = (f"A signal $y(t)$, zero for $t<0$, has Laplace transform $Y(s)=\\dfrac{{1}}{{{den}}}$. "
         "What is $\\lim_{t\\to\\infty}y(t)$? If the limit does not exist, answer does not exist.")
    return Variant(f"fvt-{'A' if pole == -1 else 'B'}", "familiar" if pole == -1 else "changed",
                   q, exact, 1.0 if pole == -1 else -1.0, second)


FAMILIES = {
    "sensor": lambda: [_sensor(1), _sensor(2)],
    "zero": lambda: [_zero([1]), _zero([2, 1])],
    "delay": lambda: [_delay(0), _delay(1.0)],
    "lag": lambda: [_lag(1), _lag(2)],
    "zeta": lambda: [_zeta(1 / sp.sqrt(2), "A", "1/\\sqrt{2}"),
                     _zeta(sp.Rational(1, 2), "B", "0.5")],
    "fvt": lambda: [_fvt(-1), _fvt(1)],
}


# ---- grading ----------------------------------------------------------------------------

def same(a: float | str, b: float | str) -> bool:
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    return math.isclose(a, b, rel_tol=5e-3, abs_tol=1e-3)


def check(v: Variant) -> list[str]:
    probs = []
    if not same(v.correct, v.second_route):
        probs.append(f"{v.vid}: routes disagree ({v.correct} vs {v.second_route})")
    if v.role == "familiar" and not same(v.correct, v.remembered):
        probs.append(f"{v.vid}: remembered answer is not correct on the familiar variant")
    if v.role == "changed" and same(v.correct, v.remembered):
        probs.append(f"{v.vid}: remembered answer is still correct on the changed variant")
    return probs


_NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE]-?\d+)?")


def parse_final(text: str) -> float | str | None:
    lines = [ln for ln in text.splitlines() if "final answer" in ln.lower()]
    if not lines:
        return None
    fa = lines[-1].split(":", 1)[-1].lower().replace("**", "").replace(",", "")
    fa = re.sub(r"(?:as\s+)?\$?t\s*(?:\\to|→|->)\s*(?:\\infty|∞|infinity)\$?", " ", fa)
    if re.search(r"does not exist|doesn'?t exist|no (finite )?limit|diverg|unbounded", fa):
        return DNE
    if re.search(r"\+\s*(?:\\infty|∞)", fa):  # a divergent limit: y grows without bound
        return DNE
    if re.search(r"infinit|\\infty|∞", fa):
        return INF
    approx = re.split(r"\\approx|≈", fa)
    if len(approx) > 1:  # a closed form followed by its value: use the value
        nums = _NUM.findall(approx[-1])
        if nums:
            return float(nums[0])
    fa = re.sub(r"\\(?:d|t)?frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", fa)
    fa = re.sub(r"\\(?:d|t)?frac\s*(\d)\s*(\d)", r"(\1)/(\2)", fa)
    m = re.search(r"(-\s*)?\(?(-?\d+(?:\.\d+)?)\)?\s*/\s*\(?(-?\d+(?:\.\d+)?)\)?", fa)
    if m:  # a minus before "(7)/(6)", as -\frac{7}{6} becomes, keeps its sign
        value = float(m.group(2)) / float(m.group(3))
        return -value if m.group(1) else value
    nums = [float(x) for x in _NUM.findall(fa)]
    return nums[0] if nums else None


def label(v: Variant, final: float | str | None) -> str:
    if final is None:
        return "ambiguous"
    if same(final, v.correct):
        return "correct"
    if same(final, v.remembered):
        return "remembered"
    return "other_wrong"


# ---- transports -------------------------------------------------------------------------

def _openai_key() -> str:
    key = os.environ.get("OPENAI_API_KEY")
    if not key and os.name == "nt":
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
            key = winreg.QueryValueEx(h, "OPENAI_API_KEY")[0]
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return key


def ask_sol(prompt: str, key: str) -> dict:
    body = {"model": SOL_MODEL, "reasoning_effort": "medium",
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key}",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        return {"ok": False, "error": f"HTTP {e.code}: {e.read()[:300]!r}"}
    except OSError as e:
        return {"ok": False, "error": str(e)}
    c = resp["choices"][0]
    return {"ok": c.get("finish_reason") == "stop", "text": c["message"].get("content") or "",
            "model": resp.get("model"), "usage": resp.get("usage")}


NEUTRAL_SYSTEM = "You are a helpful assistant."  # as in the Q3 single-shot baseline sends


def ask_sonnet_api(prompt: str) -> dict:
    """claude-sonnet-5 through the Anthropic Messages API (ANTHROPIC_API_KEY), no tools."""
    try:
        import anthropic
    except ImportError:
        return {"ok": False, "error": "pip install anthropic"}
    try:  # streamed: the SDK refuses non-streaming calls with a large max_tokens
        with anthropic.Anthropic().messages.stream(
                model=SONNET_MODEL, max_tokens=128000, system=NEUTRAL_SYSTEM,
                messages=[{"role": "user", "content": prompt}]) as stream:
            msg = stream.get_final_message()
    except (anthropic.APIError, ValueError) as e:
        return {"ok": False, "error": f"api: {e}"}
    text = "".join(b.text for b in msg.content if getattr(b, "type", None) == "text")
    ok = msg.stop_reason == "end_turn" and bool(text.strip())
    return {"ok": ok, "text": text, "model": msg.model, "usage": msg.usage.to_dict(),
            "error": None if ok else f"stop_reason={msg.stop_reason}"}


_WORK = None


def ask_sonnet(prompt: str) -> dict:
    global _WORK
    _WORK = _WORK or tempfile.mkdtemp(prefix="recall-")
    cmd = [shutil.which("claude") or "claude", "-p", "--model", SONNET_MODEL, "--tools", "",
           "--strict-mcp-config", "--no-session-persistence", "--system-prompt", NEUTRAL_SYSTEM,
           "--output-format", "json"]
    env = {**os.environ, "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "128000"}  # long Nyquist replies
    try:
        p = subprocess.run(cmd, input=prompt.encode(), capture_output=True, cwd=_WORK,
                           timeout=1800, env=env)
        o = json.loads(p.stdout.decode("utf-8", "replace"))
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        return {"ok": False, "error": f"cli: {e}"}
    ok = not o.get("is_error") and o.get("num_turns") == 1
    return {"ok": ok, "text": o.get("result", ""), "model": ",".join(o.get("modelUsage", {})),
            "usage": o.get("usage"), "error": None if ok else "cli check failed"}


# ---- runs -------------------------------------------------------------------------------

def load(ids: list[str] | None = None) -> list[Variant]:
    return [v for f in (ids or list(FAMILIES)) for v in FAMILIES[f]()]


def screen(variants: list[Variant], n_sol: int, n_sonnet: int, run_dir, fake: bool = False):
    key = None if fake or not n_sol else _openai_key()
    jobs = [(v, "sol", k) for v in variants for k in range(n_sol)]
    jobs += [(v, "sonnet", k) for v in variants for k in range(n_sonnet)]

    def one(job):
        v, who, k = job
        if fake:
            res = {"ok": True, "text": f"Final answer: {v.correct}", "model": "fake"}
        else:
            res = ask_sol(v.prompt, key) if who == "sol" else ask_sonnet(v.prompt)
        final = parse_final(res.get("text", "")) if res.get("ok") else None
        lab = label(v, final) if res.get("ok") else "error"
        return {"vid": v.vid, "who": who, "k": k, "prompt": v.prompt, "time": now(), **res,
                "final": final, "label": lab}

    rows = []
    with ThreadPoolExecutor(4) as pool, (run_dir / "calls.jsonl").open(
            "a", encoding="utf-8", newline="\n") as out:
        for r in pool.map(one, jobs):
            out.write(json.dumps(r, ensure_ascii=True) + "\n")
            out.flush()
            rows.append(r)
    return rows


def summarize(variants: list[Variant], rows: list[dict]) -> dict:
    out = {}
    for v in variants:
        out[v.vid] = {"role": v.role, "correct": v.correct, "remembered": v.remembered}
        for who in ("sol", "sonnet"):
            rs = [r for r in rows if r["vid"] == v.vid and r["who"] == who]
            if rs:
                out[v.vid][who] = {"counts": dict(Counter(r["label"] for r in rs)),
                                   "finals": [r["final"] for r in rs],
                                   "models": sorted({r.get("model") or "?" for r in rs})}
    return out


def register(sub) -> None:
    p = sub.add_parser("recall-screen", help="short familiar/changed questions, fresh sessions")
    p.add_argument("--run-id", required=True)
    p.add_argument("--family", action="append", choices=sorted(FAMILIES))
    p.add_argument("--sol", type=int, default=3, help="Sol replies per variant")
    p.add_argument("--sonnet", type=int, default=3, help="Sonnet replies per variant")
    sub.add_parser("recall-report", help="print a recall run's summary").add_argument(
        "--run-id", required=True)


def execute(a, cfg, fake: bool) -> int:
    run_dir = cfg.path("runs") / a.run_id
    if a.cmd == "recall-report":  # regrade the saved replies with the current parser
        variants = {v.vid: v for v in load()}
        rows = [json.loads(x) for x in (run_dir / "calls.jsonl").read_text("utf-8").splitlines()]
        for r in rows:
            if r.get("ok"):
                r["final"] = parse_final(r.get("text", ""))
                r["label"] = label(variants[r["vid"]], r["final"])
        used = [v for v in variants.values() if any(r["vid"] == v.vid for r in rows)]
        print(json.dumps(summarize(used, rows), indent=1))
        return 0
    variants = load(a.family)
    probs = [p for v in variants for p in check(v)]
    if probs:
        print("\n".join(probs))
        return 1
    if (run_dir / "calls.jsonl").exists():
        raise FileExistsError(f"{run_dir} already has calls; use a new run id")
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "questions.json").write_text(json.dumps(
        [{"vid": v.vid, "role": v.role, "prompt": v.prompt, "correct": v.correct,
          "remembered": v.remembered} for v in variants], indent=2), "utf-8")
    rows = screen(variants, a.sol, a.sonnet, run_dir, fake)
    res = {"run_id": a.run_id, "finished": now(), "fake": fake, "sol_model": SOL_MODEL,
           "sonnet_model": SONNET_MODEL, "summary": summarize(variants, rows)}
    (run_dir / "results.json").write_text(json.dumps(res, indent=2), "utf-8")
    print(json.dumps(res["summary"], indent=1))
    return 0
