#!/usr/bin/env python3
"""Validate the non-negotiable content and formatting rules for Mode E DOCX."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn


FONT = "楷体"
SIZE_PT = 12.0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("docx", type=Path)
    return parser.parse_args()


def style_chain(style):
    """Yield a style and its ancestors without looping forever."""
    seen = set()
    while style is not None and style.style_id not in seen:
        seen.add(style.style_id)
        yield style
        style = style.base_style


def style_east_asia(style):
    r_pr = style.element.rPr
    if r_pr is None or r_pr.rFonts is None:
        return None
    return r_pr.rFonts.get(qn("w:eastAsia"))


def effective_font_and_size(run, paragraph, normal_style):
    """Resolve direct formatting first, then character/paragraph/Normal styles."""
    r_pr = run._r.rPr
    r_fonts = r_pr.rFonts if r_pr is not None else None
    east_asia = r_fonts.get(qn("w:eastAsia")) if r_fonts is not None else None
    size = run.font.size

    styles = []
    if run.style is not None:
        styles.extend(style_chain(run.style))
    if paragraph.style is not None:
        styles.extend(style_chain(paragraph.style))
    styles.extend(style_chain(normal_style))

    for style in styles:
        if east_asia is None:
            east_asia = style_east_asia(style)
        if size is None:
            size = style.font.size
        if east_asia is not None and size is not None:
            break
    return east_asia, size


def main() -> int:
    path = parse_args().docx.expanduser().resolve()
    errors: list[str] = []
    doc = Document(path)
    text = "\n".join(p.text for p in doc.paragraphs)

    for token, label in (("→", "arrow"), ("——", "double em dash"), ("Key Takeaway：", "Key Takeaway colon")):
        if token in text:
            errors.append(f"{label}: {text.count(token)}")
    if re.search(r"[\uac00-\ud7af]", text):
        errors.append("Korean characters found")

    red_runs = 0
    bad_fonts = 0
    bad_sizes = 0
    bad_bold = 0
    q_count = a_count = req_count = rea_count = 0
    normal_style = doc.styles["Normal"]

    for paragraph in doc.paragraphs:
        kind = None
        if paragraph.text.startswith("Q："):
            kind = "Q"
            q_count += 1
        elif paragraph.text.startswith("A："):
            kind = "A"
            a_count += 1
        elif paragraph.text.startswith("Re Q："):
            kind = "Re Q"
            req_count += 1
        elif paragraph.text.startswith("Re A："):
            kind = "Re A"
            rea_count += 1

        visible_runs = [run for run in paragraph.runs if run.text]
        if kind == "Q" and any(run.bold is not True for run in visible_runs):
            bad_bold += 1
        if kind in {"A", "Re Q", "Re A"} and any(run.bold is True for run in visible_runs):
            bad_bold += 1

        for run in visible_runs:
            color = run.font.color.rgb
            if color is not None and str(color).upper() in {"FF0000", "C00000"}:
                red_runs += 1
            east_asia, size = effective_font_and_size(run, paragraph, normal_style)
            if size is None or abs(size.pt - SIZE_PT) > 0.01:
                bad_sizes += 1
            if east_asia != FONT:
                bad_fonts += 1

    if red_runs:
        errors.append(f"red runs: {red_runs}")
    if bad_fonts:
        errors.append(f"runs whose effective eastAsia font is not {FONT}: {bad_fonts}")
    if bad_sizes:
        errors.append(f"runs whose effective size is not 12 pt: {bad_sizes}")
    if bad_bold:
        errors.append(f"Q/A/Re bold violations: {bad_bold}")

    with ZipFile(path) as archive:
        damaged = archive.testzip()
        if damaged:
            errors.append(f"damaged zip member: {damaged}")
        names = set(archive.namelist())
        xml = archive.read("word/document.xml").decode("utf-8")
        for tag in ("w:keepNext", "w:keepLines", "w:pageBreakBefore"):
            count = xml.count(tag)
            if count:
                errors.append(f"{tag}: {count}")
        if "<w:ins" in xml or "<w:del" in xml:
            errors.append("tracked changes found")
        if any(name.startswith("word/comments") for name in names):
            errors.append("comments found")

    print(f"file={path}")
    print(f"paragraphs={len(doc.paragraphs)} chars={len(text)} Q={q_count} A={a_count} ReQ={req_count} ReA={rea_count}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
