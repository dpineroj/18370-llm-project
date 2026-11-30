"""Entry formats for Q1: frontmatter schemas, body layout and Final Answer rules.

Two kinds of entry live in the repo, one Markdown file with YAML frontmatter per
problem:

* problem transcriptions, ``problems/<tier>/NN.md``
* Q1 answer records, ``q1/<tier>/NN.md``

This module parses and serializes entries and checks one entry at a time. It
does no file I/O; reading files, scanning the tree, ``status`` and ``build``
live in :mod:`tools.q1`.

Every check returns :class:`Issue` objects that carry the file path (and a line
number where one is meaningful), so messages can be printed as-is.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

import yaml
from frontmatter.default_handlers import YAMLHandler

from tools.paths import TIERS

# --------------------------------------------------------------------------
# Vocabulary

TRANSCRIPTION_STATUSES = ("todo", "transcribed", "double_checked")
ANSWER_STATUSES = ("unsolved", "drafted", "verified", "flagged", "omitted")
ANSWER_TYPES = (
    "numeric",
    "symbolic",
    "boolean",
    "proof",
    "design",
    "computational",
    "multi_part",
)
LONG_FORM_TYPES = frozenset({"proof", "design", "computational", "multi_part"})
NEVER_BUILT_STATUSES = frozenset({"unsolved", "omitted"})
ANSWER_SECTIONS = ("Final Answer", "Working", "Verification")

PROBLEM_KEYS = (
    "tier",
    "number",
    "source_page",
    "has_figure",
    "figure_notes",
    "computational",
    "transcription_status",
)
ANSWER_KEYS = (
    "id",
    "tier",
    "number",
    "answer_type",
    "status",
    "confidence",
    "solved_by",
    "verification",
    "topics",
    "twists",
    "deliverables_count",
    "checks",
    "triage_rounds",
    "verify_script",
    "evidence_hashes",
    "notes",
)
SOLVED_BY_KEYS = ("model", "version", "effort", "tools")
VERIFICATION_KEYS = ("method", "agrees")

# The verification gate: one result per check. `n/a` means "not applicable or
# not run" and is the blank value; `pass` is only ever written after the check
# actually ran and passed.
CHECK_KEYS = (
    "ab_agree",
    "deliverables",
    "twists",
    "conventions",
    "limiting_cases",
    "units",
    "red_team",
    "type_specific",
    "cross_problem",
)
CHECK_RESULTS = ("pass", "fail", "n/a")
# Checks that must be `pass` (not merely non-failing) before `status: verified`.
REQUIRED_FOR_VERIFIED = ("ab_agree", "deliverables", "conventions", "red_team")

# Values of a record nobody has worked on yet. `init` refuses a template whose
# fields differ from these, so it can never stamp data into 147 files.
BLANK_PROBLEM_FIELDS: dict[str, Any] = {
    "source_page": None,
    "has_figure": False,
    "figure_notes": "",
    "computational": False,
    "transcription_status": "todo",
}
BLANK_ANSWER_FIELDS: dict[str, Any] = {
    "answer_type": None,
    "status": "unsolved",
    "confidence": None,
    "solved_by": [],
    "verification": {"method": "", "agrees": None},
    "topics": [],
    "twists": [],
    "deliverables_count": None,
    "checks": dict.fromkeys(CHECK_KEYS, "n/a"),
    "triage_rounds": 0,
    "verify_script": "",
    "evidence_hashes": {},
    "notes": "",
}


def answer_id(tier: str, number: int) -> str:
    """Submission heading id, e.g. ``1.7.easy``.

    Numbering restarts in each tier, so the tier is part of the id (format
    confirmed by the TA on Piazza).
    """
    return f"1.{number}.{tier}"


# --------------------------------------------------------------------------
# Issues


@dataclass(frozen=True)
class Issue:
    level: str  # "error" or "warning"
    path: str  # repo-relative, forward slashes
    message: str
    line: int | None = None

    @property
    def is_error(self) -> bool:
        return self.level == "error"

    def __str__(self) -> str:
        where = f"{self.path}:{self.line}" if self.line else self.path
        return f"{self.level.upper()} {where}: {self.message}"


def error(path: str, message: str, line: int | None = None) -> Issue:
    return Issue("error", path, message, line)


def warning(path: str, message: str, line: int | None = None) -> Issue:
    return Issue("warning", path, message, line)


def show(value: Any) -> str:
    """A value as it would be written in YAML, for messages."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return repr(value)
    return str(value)


# --------------------------------------------------------------------------
# Parsing and serialization


class EntryParseError(ValueError):
    """The text is not Markdown with a readable YAML frontmatter block."""


@dataclass
class Entry:
    meta: dict[str, Any]
    body: str  # everything after the frontmatter, blank lines at both ends removed
    body_line: int = 1  # file line on which `body` starts (for messages)


_FRONTMATTER = YAMLHandler()


def _one_line(text: object) -> str:
    return " ".join(str(text).split())


def parse_entry(text: str) -> Entry:
    """Split ``text`` (LF line endings, no BOM) into frontmatter and body."""
    if not _FRONTMATTER.detect(text):
        raise EntryParseError("file must start with a `---` line opening the YAML frontmatter")
    try:
        fm, content = _FRONTMATTER.split(text)
    except ValueError:
        raise EntryParseError("YAML frontmatter is not closed by a `---` line") from None
    try:
        meta = _FRONTMATTER.load(fm)
    except yaml.YAMLError as exc:
        raise EntryParseError(f"frontmatter is not valid YAML: {_one_line(exc)}") from None
    if meta is None:
        meta = {}
    if not isinstance(meta, dict):
        raise EntryParseError("frontmatter must be a YAML mapping of `key: value` lines")
    body = content.strip("\n")
    body_line = 1
    if body:
        start = len(text.rstrip("\n")) - len(body)
        body_line = text.count("\n", 0, start) + 1
    return Entry(meta, body, body_line)


class _Dumper(yaml.SafeDumper):
    """SafeDumper with stable, diff-friendly string styles.

    * multi-line strings use the literal ``|`` style (backslashes stay as-is)
    * empty strings are written ``""``
    * everything else uses PyYAML's choice: plain, or single-quoted when
      needed. Neither escapes backslashes, so LaTeX is stored verbatim.
    """


class _Quoted(str):
    """A string that is always written double-quoted (used for ``id``)."""


_STR_TAG = "tag:yaml.org,2002:str"


def _represent_str(dumper: yaml.SafeDumper, value: str) -> yaml.ScalarNode:
    if "\n" in value:
        return dumper.represent_scalar(_STR_TAG, value, style="|")
    if value == "":
        return dumper.represent_scalar(_STR_TAG, value, style='"')
    return dumper.represent_scalar(_STR_TAG, value)


def _represent_quoted(dumper: yaml.SafeDumper, value: _Quoted) -> yaml.ScalarNode:
    return dumper.represent_scalar(_STR_TAG, str(value), style='"')


_Dumper.add_representer(str, _represent_str)
_Dumper.add_representer(_Quoted, _represent_quoted)

_SIMPLE_ID = re.compile(r"[A-Za-z0-9._-]+")


def dump_frontmatter(meta: Mapping[str, Any]) -> str:
    """YAML text for ``meta``, keys in their given order, ending in a newline."""
    data = dict(meta)
    if isinstance(data.get("id"), str) and _SIMPLE_ID.fullmatch(data["id"]):
        data["id"] = _Quoted(data["id"])
    return yaml.dump(
        data,
        Dumper=_Dumper,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
        width=float("inf"),
    )


def serialize_entry(meta: Mapping[str, Any], body: str) -> str:
    """The canonical file text for an entry (LF line endings).

    ``parse_entry(serialize_entry(m, b))`` gives back ``m`` and ``b`` exactly,
    and serializing again gives identical text.
    """
    text = "---\n" + dump_frontmatter(meta) + "---\n"
    body = body.strip("\n")
    if body:
        text += "\n" + body + "\n"
    return text


# --------------------------------------------------------------------------
# Body sections


@dataclass(frozen=True)
class Section:
    title: str  # "" for text before the first heading
    text: str  # content with blank lines at both ends removed
    heading_line: int  # file line of the `## ` heading (first body line for preamble)
    first_line: int  # file line of the first content line


_SECTION_HEADING = re.compile(r"^##[ \t]+(.+?)[ \t]*$")
_FENCE_OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def trim_blank_lines(lines: list[str], first_line: int) -> tuple[str, int]:
    start, end = 0, len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return "\n".join(lines[start:end]), first_line + start


def split_sections(body: str, body_line: int = 1) -> tuple[Section, list[Section]]:
    """Split a body at its ``## `` headings (ignoring headings inside code fences).

    Returns the text before the first heading and the list of sections.
    """
    raw: list[tuple[str, int, list[str]]] = [("", body_line, [])]
    fence: str | None = None
    for offset, line in enumerate(body.split("\n")):
        if fence is not None:
            closing = line.strip()
            if len(closing) >= len(fence) and set(closing) == {fence[0]}:
                fence = None
        else:
            opened = _FENCE_OPEN.match(line)
            if opened:
                fence = opened.group(1)
            else:
                heading = _SECTION_HEADING.match(line)
                if heading:
                    raw.append((heading.group(1), body_line + offset, []))
                    continue
        raw[-1][2].append(line)

    sections = []
    for title, heading_line, lines in raw:
        content_start = heading_line if title == "" else heading_line + 1
        text, first_line = trim_blank_lines(lines, content_start)
        sections.append(Section(title, text, heading_line, first_line))
    return sections[0], sections[1:]


def answer_sections(entry: Entry, path: str) -> tuple[dict[str, Section] | None, list[Issue]]:
    """The three answer sections by title, or None if the layout is wrong."""
    issues: list[Issue] = []
    preamble, sections = split_sections(entry.body, entry.body_line)
    if preamble.text:
        issues.append(
            error(
                path,
                "text before `## Final Answer` is not allowed; move it under one of the sections",
                preamble.first_line,
            )
        )
    titles = [s.title for s in sections]
    if titles != list(ANSWER_SECTIONS):
        found = ", ".join(f"`## {t}`" for t in titles) or "none"
        issues.append(
            error(
                path,
                "body must contain exactly the headings `## Final Answer`, `## Working`, "
                f"`## Verification`, in that order (found: {found})",
                entry.body_line,
            )
        )
        return None, issues
    return {s.title: s for s in sections}, issues


def final_answer(entry: Entry) -> str:
    """The Final Answer text of an answer record ("" if empty or unreadable)."""
    sections, _ = answer_sections(entry, "")
    return sections["Final Answer"].text if sections else ""


# --------------------------------------------------------------------------
# Final Answer formatting rules


@dataclass
class _MathScan:
    outside: str  # the text with math (and its delimiters) blanked out
    problems: list[tuple[int, str]]  # (line offset, message)


def _scan_math(text: str) -> _MathScan:
    """Track $...$ and $$...$$ regions; report delimiters that never close.

    A backslash escapes the next character, so ``\\$`` is a literal dollar and
    ``\\\\`` (a LaTeX line break) is not an escape of what follows. Line
    structure is preserved in ``outside`` so line numbers line up.
    """
    out: list[str] = []
    problems: list[tuple[int, str]] = []
    state: str | None = None  # None, "inline" or "display"
    open_line = line = 0
    i, n = 0, len(text)

    def keep(ch: str) -> str:
        return ch if (state is None or ch == "\n") else " "

    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            out.append(keep(ch))
            out.append(keep(text[i + 1]))
            line += text[i + 1] == "\n"
            i += 2
            continue
        if ch == "\n":
            line += 1
            out.append("\n")
            i += 1
            continue
        if text.startswith("$$", i):
            if state is None:
                state, open_line = "display", line
            elif state == "display":
                state = None
            else:
                problems.append((line, "`$$` inside inline math; close the inline `$...$` first"))
                state = None
            out.append("  ")
            i += 2
            continue
        if ch == "$":
            if state is None:
                state, open_line = "inline", line
            elif state == "inline":
                state = None
            else:
                problems.append((line, "single `$` inside a `$$` display block"))
            out.append(" ")
            i += 1
            continue
        out.append(keep(ch))
        i += 1

    if state == "inline":
        problems.append((open_line, "unbalanced `$`: inline math opened here is never closed"))
    elif state == "display":
        problems.append((open_line, "unbalanced `$$`: display block opened here is never closed"))
    return _MathScan("".join(out), problems)


_ESCAPED = re.compile(r"\\.")
_IMG_HTML = re.compile(r"<img\b", re.IGNORECASE)
_URL = re.compile(r"\b(?:https?|ftps?|file)://|\bwww\.[a-z0-9-]+\.[a-z]|\bmailto:", re.IGNORECASE)
_MD_LINK = re.compile(r"(?<!!)\[[^\]\n]*\]\([^)\n]*\)")
_MD_LINK_DEF = re.compile(r"^ {0,3}\[[^\]\n]+\]:[ \t]*\S")
_ATX_HEADING = re.compile(r"^ {0,3}#{1,6}(?:[ \t]|$)")
_SETEXT_UNDERLINE = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")


def check_final_answer(text: str, first_line: int, path: str) -> list[Issue]:
    """Formatting errors in a Final Answer that would break or void the submission."""
    issues: list[Issue] = []
    scan = _scan_math(text)
    for offset, message in scan.problems:
        issues.append(error(path, message, first_line + offset))

    previous_blank = True
    for offset, (raw, outside) in enumerate(
        zip(text.split("\n"), scan.outside.split("\n"), strict=True)
    ):
        line = first_line + offset
        if "$$" in _ESCAPED.sub("", raw) and raw.strip() != "$$":
            issues.append(
                error(
                    path,
                    "`$$` must be alone on its own line: write display math as a `$$` line, "
                    "the math, then a `$$` line",
                    line,
                )
            )
        if "![" in raw:
            issues.append(
                error(path, "image syntax `![` is not allowed; the grader sees text only", line)
            )
        if _IMG_HTML.search(raw):
            issues.append(
                error(path, "`<img>` tag is not allowed; the grader sees text only", line)
            )
        if _URL.search(raw):
            issues.append(error(path, "URL is not allowed in the Final Answer", line))
        elif _MD_LINK.search(outside) or _MD_LINK_DEF.match(outside):
            issues.append(error(path, "Markdown link is not allowed in the Final Answer", line))
        if _ATX_HEADING.match(outside):
            issues.append(
                error(
                    path,
                    "Markdown heading in the Final Answer would break the submission's "
                    "`### 1.N.<tier>` structure",
                    line,
                )
            )
        elif (
            _SETEXT_UNDERLINE.match(outside)
            # A bullet whose text is all inline math ("- $x=1$") reduces to "-" once math
            # is blanked out; only a line that is dashes/equals in the raw text underlines.
            and _SETEXT_UNDERLINE.match(raw)
            and not previous_blank
        ):
            issues.append(
                error(
                    path,
                    "a line of only `=` or `-` turns the line above it into a Markdown heading",
                    line,
                )
            )
        previous_blank = not raw.strip()
    return issues


# --------------------------------------------------------------------------
# Frontmatter checks


def is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _names(keys: list[str]) -> str:
    return ", ".join(f"`{k}`" for k in keys)


class _Checker:
    """Collects frontmatter errors for one file."""

    def __init__(self, path: str, meta: Mapping[str, Any]):
        self.path = path
        self.meta = meta
        self.issues: list[Issue] = []

    def fail(self, message: str) -> None:
        self.issues.append(error(self.path, message))

    def keys(self, mapping: Mapping[str, Any], expected: tuple[str, ...], where: str) -> None:
        missing = [k for k in expected if k not in mapping]
        unknown = [str(k) for k in mapping if k not in expected]
        if missing:
            self.fail(f"{where} is missing {_names(missing)}")
        if unknown:
            self.fail(f"{where} has unknown {_names(unknown)} (allowed: {_names(list(expected))})")

    def enum(self, key: str, allowed: tuple[str, ...], nullable: bool = False) -> bool:
        if key not in self.meta:
            return False
        value = self.meta[key]
        if value is None and nullable:
            return True
        if value in allowed:
            return True
        options = " | ".join(allowed) + (" | null" if nullable else "")
        self.fail(f"`{key}` must be one of {options} (got {show(value)})")
        return False

    def boolean(self, key: str) -> None:
        if key in self.meta and not isinstance(self.meta[key], bool):
            self.fail(f"`{key}` must be true or false (got {show(self.meta[key])})")

    def string(self, key: str) -> None:
        if key in self.meta and not isinstance(self.meta[key], str):
            self.fail(f'`{key}` must be a string (got {show(self.meta[key])}); use "" for none')

    def tier_and_number(
        self, tier_counts: Mapping[str, int], expected: tuple[str, int] | None
    ) -> tuple[str | None, int | None]:
        tier = self.meta.get("tier") if self.enum("tier", TIERS) else None
        number = None
        if "number" in self.meta:
            value = self.meta["number"]
            if not is_int(value):
                self.fail(f"`number` must be an integer (got {show(value)})")
            elif tier is not None and not 1 <= value <= tier_counts[tier]:
                self.fail(
                    f"`number` {value} is out of range for tier {tier} (1-{tier_counts[tier]})"
                )
            elif value < 1:
                self.fail(f"`number` must be 1 or more (got {value})")
            else:
                number = value
        if expected is not None:
            exp_tier, exp_number = expected
            if tier is not None and tier != exp_tier:
                self.fail(f"`tier` is {show(tier)} but the file is in the {exp_tier}/ folder")
            if number is not None and number != exp_number:
                self.fail(f"`number` is {number} but the file name is {exp_number:02d}.md")
        return tier, number


def check_problem_meta(
    meta: Mapping[str, Any],
    path: str,
    tier_counts: Mapping[str, int],
    expected: tuple[str, int] | None = None,
) -> list[Issue]:
    """Schema errors in a problem transcription's frontmatter.

    ``expected`` is the (tier, number) implied by the file's location; when
    given, the frontmatter must agree with it.
    """
    c = _Checker(path, meta)
    c.keys(meta, PROBLEM_KEYS, "frontmatter")
    c.tier_and_number(tier_counts, expected)
    if "source_page" in meta:
        page = meta["source_page"]
        if page is not None and not (is_int(page) and page >= 1):
            c.fail(f"`source_page` must be a page number (1 or more) or null (got {show(page)})")
    c.boolean("has_figure")
    c.string("figure_notes")
    c.boolean("computational")
    c.enum("transcription_status", TRANSCRIPTION_STATUSES)
    return c.issues


def check_answer_meta(
    meta: Mapping[str, Any],
    path: str,
    tier_counts: Mapping[str, int],
    expected: tuple[str, int] | None = None,
) -> list[Issue]:
    """Schema errors in a Q1 answer record's frontmatter.

    ``expected`` is the (tier, number) implied by the file's location; when
    given, ``tier``, ``number`` and ``id`` must all agree with it.
    """
    c = _Checker(path, meta)
    c.keys(meta, ANSWER_KEYS, "frontmatter")
    tier, number = c.tier_and_number(tier_counts, expected)

    if "id" in meta:
        value = meta["id"]
        if expected is not None:
            want: str | None = answer_id(*expected)
            source = "this file"
        elif tier is not None and number is not None:
            want = answer_id(tier, number)
            source = "its tier and number"
        else:
            want = None
        if not isinstance(value, str):
            c.fail(f'`id` must be a string like "1.1.easy" (got {show(value)})')
        elif want is not None and value != want:
            c.fail(f"`id` is {show(value)} but {source} must have id {show(want)}")

    c.enum("answer_type", ANSWER_TYPES, nullable=True)
    c.enum("status", ANSWER_STATUSES)

    if "confidence" in meta:
        value = meta["confidence"]
        if value is not None and not (_is_number(value) and 0.0 <= value <= 1.0):
            c.fail(f"`confidence` must be a number between 0 and 1, or null (got {show(value)})")

    if "solved_by" in meta:
        runs = meta["solved_by"]
        if not isinstance(runs, list):
            c.fail(f"`solved_by` must be a list of runs (got {show(runs)}); use [] for none")
        else:
            for k, run in enumerate(runs, start=1):
                where = f"`solved_by` entry {k}"
                if not isinstance(run, dict):
                    c.fail(f"{where} must be a mapping with {_names(list(SOLVED_BY_KEYS))}")
                    continue
                c.keys(run, SOLVED_BY_KEYS, where)
                model = run.get("model")
                if "model" in run and not (isinstance(model, str) and model.strip()):
                    c.fail(f"{where}: `model` must be a non-empty string (got {show(model)})")
                for key in ("version", "effort"):
                    value = run.get(key)
                    if key in run and value is not None and not isinstance(value, str):
                        c.fail(
                            f"{where}: `{key}` must be a string or null (got {show(value)}); "
                            f'quote it, e.g. {key}: "{value}"'
                        )
                tools = run.get("tools")
                if "tools" in run and not (
                    isinstance(tools, list) and all(isinstance(t, str) for t in tools)
                ):
                    c.fail(f"{where}: `tools` must be a list of strings (got {show(tools)})")

    if "verification" in meta:
        ver = meta["verification"]
        if not isinstance(ver, dict):
            c.fail("`verification` must be a mapping with `method` and `agrees`")
        else:
            c.keys(ver, VERIFICATION_KEYS, "`verification`")
            if "method" in ver and not isinstance(ver["method"], str):
                c.fail(f"`verification.method` must be a string (got {show(ver['method'])})")
            agrees = ver.get("agrees")
            if "agrees" in ver and agrees is not None and not isinstance(agrees, bool):
                c.fail(f"`verification.agrees` must be true, false or null (got {show(agrees)})")

    for key in ("topics", "twists"):
        if key in meta:
            value = meta[key]
            if not (
                isinstance(value, list) and all(isinstance(t, str) and t.strip() for t in value)
            ):
                c.fail(
                    f"`{key}` must be a list of non-empty strings (got {show(value)}); [] for none"
                )

    if "deliverables_count" in meta:
        value = meta["deliverables_count"]
        if value is not None and not (is_int(value) and value >= 1):
            c.fail(
                f"`deliverables_count` must be an integer (1 or more) or null (got {show(value)})"
            )

    if "checks" in meta:
        checks = meta["checks"]
        if not isinstance(checks, dict):
            c.fail(f"`checks` must map each check name to pass | fail | n/a (got {show(checks)})")
        else:
            c.keys(checks, CHECK_KEYS, "`checks`")
            for key, value in checks.items():
                if key in CHECK_KEYS and value not in CHECK_RESULTS:
                    c.fail(f"`checks.{key}` must be pass | fail | n/a (got {show(value)})")

    if "triage_rounds" in meta:
        value = meta["triage_rounds"]
        if not (is_int(value) and value >= 0):
            c.fail(f"`triage_rounds` must be an integer (0 or more) (got {show(value)})")

    c.string("verify_script")
    if "evidence_hashes" in meta:
        value = meta["evidence_hashes"]
        keys = {"problem", "final_answer", "verify_script"}
        if not isinstance(value, dict) or (
            value
            and (
                set(value) != keys
                or any(
                    not isinstance(v, str) or re.fullmatch(r"[0-9a-f]{64}", v) is None
                    for v in value.values()
                )
            )
        ):
            c.fail(
                "`evidence_hashes` must be empty or exactly three SHA-256 hex digests: "
                "problem, final_answer, verify_script"
            )
    c.string("notes")
    return c.issues


# --------------------------------------------------------------------------
# Whole-entry checks


def check_problem(
    entry: Entry,
    path: str,
    tier_counts: Mapping[str, int],
    expected: tuple[str, int] | None = None,
) -> list[Issue]:
    """All errors and warnings for one problem transcription."""
    issues = check_problem_meta(entry.meta, path, tier_counts, expected)
    meta = entry.meta
    status = meta.get("transcription_status")
    if status in ("transcribed", "double_checked"):
        if not entry.body.strip():
            issues.append(
                error(
                    path, f"transcription_status is `{status}` but the problem statement is empty"
                )
            )
        notes = meta.get("figure_notes")
        if meta.get("has_figure") is True and not (isinstance(notes, str) and notes.strip()):
            issues.append(
                warning(path, "has_figure is true but figure_notes is empty; describe the figure")
            )
    return issues


def check_answer(
    entry: Entry,
    path: str,
    tier_counts: Mapping[str, int],
    short_answer_chars: int,
    expected: tuple[str, int] | None = None,
) -> list[Issue]:
    """All errors and warnings for one Q1 answer record."""
    meta = entry.meta
    issues = check_answer_meta(meta, path, tier_counts, expected)
    sections, body_issues = answer_sections(entry, path)
    issues += body_issues

    final = sections["Final Answer"] if sections else None
    final_text = final.text if final else ""
    if final is not None and final_text:
        issues += check_final_answer(final_text, final.first_line, path)

    if meta.get("status") == "verified":
        if sections is not None and not final_text:
            issues.append(error(path, "status is `verified` but `## Final Answer` is empty"))
        ver = meta.get("verification")
        ver = ver if isinstance(ver, dict) else {}
        agrees = ver.get("agrees")
        if agrees is not True:
            issues.append(
                error(
                    path,
                    f"status is `verified` but `verification.agrees` is {show(agrees)}; "
                    "it must be true",
                )
            )
        method = ver.get("method")
        if not (isinstance(method, str) and method.strip()):
            issues.append(
                error(
                    path,
                    "status is `verified` but `verification.method` is empty; "
                    "record how the answer was independently checked",
                )
            )
        checks = meta.get("checks")
        checks = checks if isinstance(checks, dict) else {}
        failed = [k for k in CHECK_KEYS if checks.get(k) == "fail"]
        if failed:
            issues.append(
                error(path, f"status is `verified` but {_names(failed)} failed in `checks`")
            )
        not_passed = [k for k in REQUIRED_FOR_VERIFIED if checks.get(k) != "pass"]
        if not_passed:
            issues.append(
                error(
                    path,
                    f"status is `verified` but {_names(not_passed)} must be `pass` in `checks`",
                )
            )
        script = meta.get("verify_script")
        if not (isinstance(script, str) and script.strip()):
            issues.append(
                error(path, "status is `verified` but `verify_script` is empty; record its path")
            )
        if meta.get("answer_type") is None:
            issues.append(warning(path, "verified answer has no `answer_type`"))
        if not meta.get("solved_by"):
            issues.append(
                warning(
                    path,
                    "verified answer has no `solved_by` entry; the models used must be disclosed",
                )
            )

    answer_type = meta.get("answer_type")
    if answer_type in LONG_FORM_TYPES and final_text and len(final_text) < short_answer_chars:
        issues.append(
            warning(
                path,
                f"Final Answer is only {len(final_text)} characters for answer_type "
                f"`{answer_type}` (warning below {short_answer_chars})",
                final.first_line if final else None,
            )
        )
    return issues
