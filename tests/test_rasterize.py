from __future__ import annotations

import pymupdf
import pytest

from tools.rasterize import page_filename, rasterize_pdf


def _make_pdf(path, pages):
    doc = pymupdf.open()
    for i in range(pages):
        page = doc.new_page(width=144, height=144)  # 2 x 2 inches
        page.insert_text((20, 72), f"page {i + 1}")
    doc.save(path)
    doc.close()


def test_page_filename_padding():
    assert page_filename(1, 52) == "page-01.png"
    assert page_filename(52, 52) == "page-52.png"
    assert page_filename(7, 120) == "page-007.png"


def test_renders_skips_and_forces(tmp_path):
    pdf = tmp_path / "doc.pdf"
    _make_pdf(pdf, 3)
    out = tmp_path / "pages"

    first = rasterize_pdf(pdf, out, dpi=36)
    assert first.page_count == 3
    assert [p.name for p in first.rendered] == ["page-01.png", "page-02.png", "page-03.png"]
    assert sorted(p.name for p in out.iterdir()) == ["page-01.png", "page-02.png", "page-03.png"]
    assert pymupdf.Pixmap(str(out / "page-01.png")).width == 72  # 2 in at 36 dpi

    second = rasterize_pdf(pdf, out, dpi=36)
    assert second.rendered == [] and len(second.skipped) == 3

    forced = rasterize_pdf(pdf, out, dpi=72, force=True)
    assert len(forced.rendered) == 3
    assert pymupdf.Pixmap(str(out / "page-01.png")).width == 144


def test_dry_run_writes_nothing(tmp_path):
    pdf = tmp_path / "doc.pdf"
    _make_pdf(pdf, 2)
    result = rasterize_pdf(pdf, tmp_path / "pages", dry_run=True)
    assert len(result.rendered) == 2
    assert not (tmp_path / "pages").exists()


def test_rejects_bad_dpi_and_missing_pdf(tmp_path):
    with pytest.raises(FileNotFoundError):
        rasterize_pdf(tmp_path / "missing.pdf", tmp_path / "pages")
    pdf = tmp_path / "doc.pdf"
    _make_pdf(pdf, 1)
    with pytest.raises(ValueError):
        rasterize_pdf(pdf, tmp_path / "pages", dpi=5)
