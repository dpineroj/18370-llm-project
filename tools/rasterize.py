"""Render reference/problems.pdf to PNG page images.

The PDF's text layer loses nearly all of the math, so problems are read and
transcribed from these images instead.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

MIN_DPI, MAX_DPI = 36, 1200


@dataclass
class RasterizeResult:
    page_count: int
    rendered: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)


def page_filename(page_number: int, page_count: int) -> str:
    """``page-07.png``; zero-padded to at least two digits (three past 99 pages)."""
    width = max(2, len(str(page_count)))
    return f"page-{page_number:0{width}d}.png"


def rasterize_pdf(
    pdf: Path,
    out_dir: Path,
    dpi: int = 200,
    force: bool = False,
    dry_run: bool = False,
) -> RasterizeResult:
    """Render every page of ``pdf`` to ``out_dir/page-NN.png``.

    Pages whose PNG already exists are skipped unless ``force``. Each page is
    written to a temporary file and then renamed, so an interrupted run never
    leaves a half-written PNG under a final name.
    """
    if not pdf.is_file():
        raise FileNotFoundError(f"{pdf} not found")
    if not MIN_DPI <= dpi <= MAX_DPI:
        raise ValueError(f"dpi must be between {MIN_DPI} and {MAX_DPI} (got {dpi})")
    with pymupdf.open(pdf) as doc:
        result = RasterizeResult(page_count=doc.page_count)
        if not dry_run:
            out_dir.mkdir(parents=True, exist_ok=True)
        for index, page in enumerate(doc, start=1):
            target = out_dir / page_filename(index, doc.page_count)
            if target.exists() and not force:
                result.skipped.append(target)
                continue
            if not dry_run:
                partial = target.with_name(target.stem + ".partial.png")
                page.get_pixmap(dpi=dpi).save(partial)
                partial.replace(target)
            result.rendered.append(target)
    return result
