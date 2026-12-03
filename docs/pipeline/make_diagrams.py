# ruff: noqa: E501  (diagram label strings read better unwrapped)
"""Draw the static pipeline diagrams shown in README.md.

Run ``python docs/pipeline/make_diagrams.py`` after changing a pipeline step.
The SVGs carry no counts (those live in the README status table, refreshed on
every commit), so they only need redrawing when the process itself changes.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent
FONT = "Segoe UI, Helvetica Neue, Helvetica, Arial, sans-serif"

# kind -> (fill, stroke, title colour, body colour, dashed)
STYLE = {
    "step": ("#ffffff", "#64748b", "#0f172a", "#475569", False),
    "ok": ("#0f766e", "#0f766e", "#ffffff", "#ccfbf1", False),
    "rej": ("#fff7ed", "#ea580c", "#9a3412", "#c2410c", True),
    "rail": ("#f1f5f9", "#cbd5e1", "#0f172a", "#475569", False),
    "ext": ("#eef2ff", "#6366f1", "#312e81", "#4338ca", False),
    "dec": ("#fefce8", "#ca8a04", "#713f12", "#854d0e", False),
}
LANE_TINT = {"q1": "#eff6ff", "q2": "#f0fdf4", "q3": "#faf5ff"}
LANE_EDGE = {"q1": "#bfdbfe", "q2": "#bbf7d0", "q3": "#e9d5ff"}


class Box:
    def __init__(self, x: float, y: float, w: float, h: float) -> None:
        self.x, self.y, self.w, self.h = x, y, w, h

    @property
    def cx(self) -> float:
        return self.x + self.w / 2

    @property
    def cy(self) -> float:
        return self.y + self.h / 2

    def r(self, dy: float = 0) -> tuple[float, float]:
        return self.x + self.w, self.cy + dy

    def l(self, dy: float = 0) -> tuple[float, float]:  # noqa: E743
        return self.x, self.cy + dy

    def t(self, dx: float = 0) -> tuple[float, float]:
        return self.cx + dx, self.y

    def b(self, dx: float = 0) -> tuple[float, float]:
        return self.cx + dx, self.y + self.h


class Fig:
    def __init__(self, w: int, h: int, title: str, subtitle: str) -> None:
        self.w, self.h = w, h
        self.back: list[str] = []
        self.front: list[str] = []
        self.text(24, 34, title, 20, "#0f172a", bold=True, anchor="start")
        self.text(24, 56, subtitle, 13, "#475569", anchor="start")

    # primitives -----------------------------------------------------------
    def text(
        self,
        x: float,
        y: float,
        s: str,
        size: float,
        color: str,
        *,
        bold: bool = False,
        anchor: str = "middle",
        italic: bool = False,
        layer: str = "front",
    ) -> None:
        weight = ' font-weight="600"' if bold else ""
        style = ' font-style="italic"' if italic else ""
        (self.front if layer == "front" else self.back).append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}"{weight}{style}>{escape(s)}</text>'
        )

    def lane(self, key: str, x: float, y: float, w: float, h: float, name: str, need: str) -> None:
        self.back.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
            f'fill="{LANE_TINT[key]}" stroke="{LANE_EDGE[key]}" stroke-width="1.5"/>'
        )
        self.text(
            x + 16, y + h / 2 - 6, name, 15, "#0f172a", bold=True, anchor="start", layer="back"
        )
        self.text(x + 16, y + h / 2 + 14, need, 12, "#475569", anchor="start", layer="back")

    def box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        lines: tuple[str, ...] = (),
        kind: str = "step",
    ) -> Box:
        fill, stroke, tc, bc, dashed = STYLE[kind]
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        if kind == "dec":
            k = 16
            pts = f"{x + k},{y} {x + w - k},{y} {x + w},{y + h / 2} {x + w - k},{y + h} {x + k},{y + h} {x},{y + h / 2}"
            self.front.append(
                f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
            )
        else:
            self.front.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="1.6"{dash}/>'
            )
        n = len(lines)
        block = 17 + 15 * n
        top = y + (h - block) / 2 + 13
        self.text(x + w / 2, top, title, 14, tc, bold=True)
        for i, line in enumerate(lines):
            self.text(x + w / 2, top + 18 + 15 * i, line, 11.5, bc)
        return Box(x, y, w, h)

    def arrow(
        self,
        *pts: tuple[float, float],
        dashed: bool = False,
        label: str | None = None,
        at: tuple[float, float] | None = None,
        anchor: str = "middle",
    ) -> None:
        color = "#ea580c" if dashed else "#334155"
        marker = "url(#hr)" if dashed else "url(#hd)"
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
        self.back.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8"{dash} marker-end="{marker}"/>'
        )
        if label:
            lx, ly = at if at else ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2 - 6)
            self.text(
                lx,
                ly,
                label,
                11.5,
                "#c2410c" if dashed else "#334155",
                italic=dashed,
                anchor=anchor,
            )

    def legend(self, y: float) -> None:
        x = 24
        items = [
            ("step", "step"),
            ("dec", "decision"),
            ("ok", "accepted / done"),
            ("rej", "rejected, flagged or withdrawn"),
        ]
        for kind, label in items:
            fill, stroke, *_, dashed = STYLE[kind]
            dash = ' stroke-dasharray="4 3"' if dashed else ""
            self.front.append(
                f'<rect x="{x}" y="{y - 11}" width="22" height="14" rx="3" fill="{fill}" stroke="{stroke}"{dash}/>'
            )
            self.text(x + 30, y, label, 12, "#475569", anchor="start")
            x += 52 + 7 * len(label)
        self.back.append(
            f'<path d="M {x} {y - 4} L {x + 34} {y - 4}" stroke="#334155" stroke-width="1.8" marker-end="url(#hd)"/>'
        )
        self.text(x + 44, y, "flow", 12, "#475569", anchor="start")
        x += 90
        self.back.append(
            f'<path d="M {x} {y - 4} L {x + 34} {y - 4}" stroke="#ea580c" stroke-width="1.8" '
            f'stroke-dasharray="6 4" marker-end="url(#hr)"/>'
        )
        self.text(x + 44, y, "rework or rejection path", 12, "#475569", anchor="start")

    def svg(self) -> str:
        defs = "".join(
            f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
            for mid, c in (("hd", "#334155"), ("hr", "#ea580c"))
        )
        body = "\n".join([*self.back, *self.front])
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">\n<defs>{defs}</defs>\n'
            f'<rect width="{self.w}" height="{self.h}" rx="16" fill="#ffffff" stroke="#e2e8f0"/>\n'
            f"{body}\n</svg>\n"
        )


# Section diagrams share one grid: five columns, row 1 left to right, row 2
# right to left, rejection sinks above row 1 and below row 2.
W, BW, BH, GAP, X0 = 1100, 172, 84, 45, 34
XS = [X0 + i * (BW + GAP) for i in range(5)]
Y0, Y1, Y2, Y3 = 86, 168, 318, 452


def chain_row1(f: Fig, boxes: list[Box]) -> None:
    for a, b in zip(boxes, boxes[1:], strict=False):
        f.arrow(a.r(), b.l())


def chain_row2(f: Fig, boxes: list[Box]) -> None:
    for a, b in zip(boxes, boxes[1:], strict=False):
        f.arrow(a.l(), b.r())


def q1() -> Fig:
    f = Fig(
        W,
        590,
        "Q1 pipeline: model as solver",
        "Each of the 147 textbook problems is solved twice, attacked, and checked by a script before it counts.",
    )
    r1 = [
        f.box(XS[0], Y1, BW, BH, "Problem page", ("page-NN.png image,", "not the PDF text layer")),
        f.box(XS[1], Y1, BW, BH, "Transcribe", ("problems/<tier>/NN.md,", "re-checked vs image")),
        f.box(XS[2], Y1, BW, BH, "Solution A", ("analytical, worked", "step by step")),
        f.box(XS[3], Y1, BW, BH, "Solution B", ("independent numeric", "route (Python)")),
        f.box(
            XS[4], Y1, BW, BH, "A and B agree?", ("same final answer", "after rounding"), kind="dec"
        ),
    ]
    chain_row1(f, r1)
    r2 = [
        f.box(
            XS[4],
            Y2,
            BW,
            BH,
            "Red team",
            ("told it has an error;", "audits conventions", "and deliverables"),
        ),
        f.box(XS[3], Y2, BW, BH, "Book check", ("constants checked in", "Astrom & Murray 1st ed.")),
        f.box(XS[2], Y2, BW, BH, "Verify script", ("verify/<tier>/NN.py", "prints PASS or FAIL")),
        f.box(
            XS[1], Y2, BW, BH, "Seal evidence", ("SHA-256 input hashes;", "validate --run-verify")
        ),
        f.box(
            XS[0],
            Y2,
            BW,
            BH,
            "Verified",
            ("status: verified,", "goes in the submission"),
            kind="ok",
        ),
    ]
    f.arrow(
        r1[4].b(),
        r2[0].t(),
        label="yes",
        at=(r1[4].cx + 10, (Y1 + BH + Y2) / 2 + 4),
        anchor="start",
    )
    chain_row2(f, r2)
    # disagreement loops back to a fresh solve
    f.arrow(
        r1[4].t(),
        (r1[4].cx, Y0 + 30),
        (r1[2].cx, Y0 + 30),
        r1[2].t(),
        dashed=True,
        label="disagree: find the error and re-solve",
        at=((r1[2].cx + r1[4].cx) / 2, Y0 + 22),
    )
    sink = f.box(
        XS[3],
        Y3,
        BW * 2 + GAP,
        70,
        "Flagged, not verified",
        (
            "red-team flaw, or a value from model memory",
            "not yet confirmed in the book: fix, re-check",
        ),
        kind="rej",
    )
    f.arrow(r2[0].b(), (r2[0].cx, sink.y), dashed=True)
    f.arrow(r2[1].b(), (r2[1].cx, sink.y), dashed=True)
    stale = f.box(
        XS[0],
        Y3,
        BW * 2 + GAP,
        70,
        "Stale evidence",
        ("editing a sealed answer or script", "breaks its hash: re-verify and re-bind"),
        kind="rej",
    )
    f.arrow(r2[4].b(), (r2[4].cx, stale.y), dashed=True)
    f.arrow((stale.x + stale.w, stale.cy), (r2[2].cx, stale.cy), r2[2].b(), dashed=True)
    f.legend(570)
    return f


def q2() -> Fig:
    f = Fig(
        W,
        590,
        "Q2 pipeline: model as student",
        "We write the question; one model answers it once; a pair counts only if the question is well-formed and the answer correct.",
    )
    r1 = [
        f.box(
            XS[0], Y1, BW, BH, "Generator", ("generators/<topic>/", "symbolic + numeric", "solvers")
        ),
        f.box(XS[1], Y1, BW, BH, "20-seed gate", ("both solvers agree", "on 20 variants")),
        f.box(
            XS[2], Y1, BW, BH, "Diversity screen", ("course prompt on the", "set plus candidates")
        ),
        f.box(XS[3], Y1, BW, BH, "Emit and freeze", ("q2/items/dNNN.md,", "prompt text hashed")),
        f.box(
            XS[4],
            Y1,
            BW,
            BH,
            "Review",
            ("red team + blind", "second-model solve,", "criteria (a)-(e)"),
        ),
    ]
    chain_row1(f, r1)
    r2 = [
        f.box(
            XS[4],
            Y2,
            BW,
            BH,
            "Single shot",
            ("Sonnet stand-in, one", "fresh prompt, receipt", "saved in logs/"),
        ),
        f.box(XS[3], Y2, BW, BH, "Record", ("q2 record: reply kept", "verbatim in q2/raw/")),
        f.box(XS[2], Y2, BW, BH, "Grade", ("final answer vs the", "verified reference")),
        f.box(XS[1], Y2, BW, BH, "Accept", ("q2 accept: permanent", "ID Q2-NNN"), kind="ok"),
        f.box(XS[0], Y2, BW, BH, "Set diversity", ("whole-set audit,", "rules R1-R6")),
    ]
    f.arrow(
        r1[4].b(),
        r2[0].t(),
        label="sound",
        at=(r1[4].cx + 10, (Y1 + BH + Y2) / 2 + 4),
        anchor="start",
    )
    chain_row2(f, r2)
    top = f.box(
        XS[1],
        Y0 - 6,
        XS[4] + BW - XS[1],
        50,
        "Rejected before sending",
        ("solvers disagree  ·  draft lands in a near-duplicate cluster  ·  malformed question",),
        kind="rej",
    )
    for b in (r1[1], r1[2], r1[4]):
        f.arrow(b.t(), (b.cx, top.y + top.h), dashed=True)
    wrong = f.box(
        XS[2],
        Y3,
        BW * 2 + GAP,
        70,
        "Rejected: wrong reply",
        ("well-formed question the model missed:", "kept as a Q3 candidate"),
        kind="rej",
    )
    f.arrow(
        r2[2].b(),
        (r2[2].cx, wrong.y),
        dashed=True,
        label="wrong",
        at=(r2[2].cx + 8, (Y2 + BH + Y3) / 2 + 4),
        anchor="start",
    )
    wd = f.box(
        XS[0], Y3, BW, 70, "Withdrawn", ("persistent near-", "duplicate cluster"), kind="rej"
    )
    f.arrow(r2[4].b(), (r2[4].cx, wd.y), dashed=True)
    f.legend(570)
    return f


def q3() -> Fig:
    f = Fig(
        W,
        590,
        "Q3 pipeline: model as adversary",
        "A question counts only if it is well-formed and the baseline model gets it wrong. Drafts go to the baseline first; review effort goes to the misses.",
    )
    r1 = [
        f.box(XS[0], Y1, BW, BH, "Generator", ("a trap that changes", "the textbook answer")),
        f.box(XS[1], Y1, BW, BH, "20-seed gate", ("symbolic and numeric", "solvers agree")),
        f.box(XS[2], Y1, BW, BH, "Emit and freeze", ("q3/items/dNNN.md,", "prompt text hashed")),
        f.box(
            XS[3],
            Y1,
            BW,
            BH,
            "Baseline shot",
            ("Sonnet stand-in, sent", "exactly once, reply", "recorded as-is"),
        ),
        f.box(
            XS[4], Y1, BW, BH, "Baseline wrong?", ("graded against", "our reference"), kind="dec"
        ),
    ]
    chain_row1(f, r1)
    r2 = [
        f.box(XS[4], Y2, BW, BH, "Full review", ("red team + blind", "solve, criteria (a)-(e)")),
        f.box(XS[3], Y2, BW, BH, "Verify script", ("verify/q3/dNNN.py,", "checks that can fail")),
        f.box(XS[2], Y2, BW, BH, "Accept", ("permanent ID", "Q3-NNN"), kind="ok"),
        f.box(XS[1], Y2, BW, BH, "Diversity", ("course prompt on", "the Q3 set")),
    ]
    f.arrow(
        r1[4].b(),
        r2[0].t(),
        label="yes",
        at=(r1[4].cx + 10, (Y1 + BH + Y2) / 2 + 4),
        anchor="start",
    )
    chain_row2(f, r2)
    gate = f.box(XS[1], Y0 - 6, BW, 50, "Not emitted", ("solvers disagree",), kind="rej")
    f.arrow(r1[1].t(), (r1[1].cx, gate.y + gate.h), dashed=True)
    right = f.box(
        XS[3],
        Y0 - 6,
        BW * 2 + GAP,
        50,
        "Baseline right: rejected",
        ("well-formed ones are reused as Q2 questions (gen reuse)",),
        kind="rej",
    )
    f.arrow(
        r1[4].t(),
        (r1[4].cx, right.y + right.h),
        dashed=True,
        label="no",
        at=(r1[4].cx + 8, Y1 - 12),
        anchor="start",
    )
    fail = f.box(
        XS[3],
        Y3,
        BW * 2 + GAP,
        70,
        "Rejected: fails review",
        ("malformed or ambiguous; never edited", "and resent to the baseline"),
        kind="rej",
    )
    f.arrow(r2[0].b(), (r2[0].cx, fail.y), dashed=True)
    f.legend(570)
    return f


def overview() -> Fig:
    f = Fig(
        1240,
        760,
        "18-370 LLM project: how the whole system fits together",
        "Three parallel pipelines share one toolchain and one set of course inputs, and feed a single submission file.",
    )
    # inputs and roles
    tops = [
        ("reference/  (read-only)", ("course spec, problems.pdf,", "diversity prompt, template")),
        ("The team", ("makes the decisions:", "targets, rules, approvals")),
        ("Codex + Claude Code", ("write generators, solve,", "review, run the tools")),
        ("Answering models", ("Sonnet stand-in answers", "Q2/Q3 single shot")),
    ]
    tw = 220
    for i, (t, lines) in enumerate(tops):
        f.box(160 + i * (tw + 30), 78, tw, 64, t, lines, kind="ext" if i else "rail")
    lx, lw, lh = 24, 946, 118
    ly = [176, 316, 456]
    sx, sw, sg = 178, 136, 30
    xs = [sx + i * (sw + sg) for i in range(5)]
    f.lane("q1", lx, ly[0], lw, lh, "Q1", "solver · need 80")
    f.lane("q2", lx, ly[1], lw, lh, "Q2", "student · need 60")
    f.lane("q3", lx, ly[2], lw, lh, "Q3", "adversary · need 30")
    bh = 72

    def lane_boxes(y: float, spec: list[tuple[str, tuple[str, ...], str]]) -> list[Box]:
        out = [
            f.box(x, y + (lh - bh) / 2, sw, bh, t, ln, k)
            for x, (t, ln, k) in zip(xs, spec, strict=True)
        ]
        for a, b in zip(out, out[1:], strict=False):
            f.arrow(a.r(), b.l())
        return out

    a = lane_boxes(
        ly[0],
        [
            ("Transcribe", ("from the page image",), "step"),
            ("Solve twice", ("A analytical,", "B numeric"), "step"),
            ("Red team", ("hunt for the error",), "step"),
            ("Verify script", ("PASS / FAIL,", "hashes sealed"), "step"),
            ("Verified", ("147 problems",), "ok"),
        ],
    )
    b = lane_boxes(
        ly[1],
        [
            ("Generator", ("2 solvers agree", "on 20 seeds"), "step"),
            ("Screen + review", ("diversity, red team,", "blind solve"), "step"),
            ("Single shot", ("one reply,", "kept verbatim"), "step"),
            ("Grade", ("vs verified", "reference"), "step"),
            ("Accept", ("Q2-NNN",), "ok"),
        ],
    )
    c = lane_boxes(
        ly[2],
        [
            ("Generator", ("trap question,", "2 solvers agree"), "step"),
            ("Baseline shot", ("sent exactly once",), "step"),
            ("Baseline wrong?", ("vs reference",), "dec"),
            ("Full review", ("red team, blind", "solve, verify"), "step"),
            ("Accept", ("Q3-NNN",), "ok"),
        ],
    )
    # cross-lane hand-offs
    mid23 = (ly[1] + lh + ly[2]) / 2
    f.arrow(
        c[2].t(-20),
        (c[2].cx - 20, mid23),
        (b[1].cx + 20, mid23),
        b[1].b(20),
        dashed=True,
        label="baseline right: reuse in Q2",
        at=(b[1].cx + 30, ly[1] + lh - 8),
        anchor="start",
    )
    f.arrow(
        b[3].b(),
        (b[3].cx, mid23 + 0.1),
        c[3].t(),
        dashed=True,
        label="wrong reply: Q3 candidate",
        at=(b[3].cx + 10, ly[1] + lh - 8),
        anchor="start",
    )
    # build and grading
    build = f.box(
        1010,
        296,
        206,
        92,
        "Build submission",
        ("python -m tools", "build-submission:", "one Markdown file"),
        kind="ok",
    )
    for lane_end in (a[4], b[4], c[4]):
        f.arrow(lane_end.r(), (985, lane_end.cy), (985, build.cy), build.l())
    grade = f.box(
        1010,
        432,
        206,
        92,
        "Course grading",
        ("checkpoint 2: Dec 4", "final: Dec 9", "official baseline + rules"),
        kind="ext",
    )
    f.arrow(build.b(), grade.t())
    f.box(
        24,
        604,
        1192,
        92,
        "Shared machinery, used by every lane",
        (
            "python -m tools CLI  ·  one record per item: YAML front matter + Markdown  ·  verify/ scripts print PASS or FAIL",
            "SHA-256 evidence hashes flag stale edits  ·  validate, pytest and ruff  ·  Git history  ·  pre-commit hook refreshes the README counts",
        ),
        kind="rail",
    )
    f.legend(732)
    return f


def main() -> None:
    for name, build in (("overview", overview), ("q1", q1), ("q2", q2), ("q3", q3)):
        (OUT / f"{name}.svg").write_text(build().svg(), encoding="utf-8", newline="\n")
        print(f"wrote docs/pipeline/{name}.svg")


if __name__ == "__main__":
    main()
