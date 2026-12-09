#!/usr/bin/env python3
"""Build the v2 paper as an IEEE-style two-column Word document and PDF.

    py docs/paper_v2/build_paper.py            # paper_v2.docx + paper_v2.pdf (PDF needs Microsoft Word)
    py docs/paper_v2/build_paper.py --no-word  # .docx only

Text comes from manuscript.py, references from refs.py, figures from make_figures.py.
References are numbered in order of first citation."""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

import manuscript as M
from refs import REFS

HERE = Path(__file__).resolve().parent
DOCX, PDF = HERE / "paper_v2.docx", HERE / "paper_v2.pdf"
FONT = "Times New Roman"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
order: list[str] = []


def cite(m):
    nums = []
    for k in m.group(1).split(","):
        k = k.strip()
        if k not in REFS:
            raise KeyError(k)
        if k not in order:
            order.append(k)
        nums.append(order.index(k) + 1)
    nums.sort()
    out, i = [], 0
    while i < len(nums):                      # [1], [2]–[4] in IEEE form
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f"[{nums[i]}]" if j == i else f"[{nums[i]}]–[{nums[j]}]" if j > i + 1 else f"[{nums[i]}], [{nums[j]}]")
        i = j + 1
    return ", ".join(out)


def runs(par, text, size=10, bold=False, italic=False, caps=False):
    text = re.sub(r"\[\[(.*?)\]\]", cite, text)
    for i, part in enumerate(re.split(r"\*(.+?)\*", text)):
        if not part:
            continue
        r = par.add_run(part)
        r.font.name, r.font.size, r.bold, r.italic = FONT, Pt(size), bold, italic or (i % 2 == 1)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        if caps:
            r.font.small_caps = True
    return par


def link(par, url, size=10):
    """A clickable address in the body font."""
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), par.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r, rpr, rf, sz, t = (OxmlElement(x) for x in ("w:r", "w:rPr", "w:rFonts", "w:sz", "w:t"))
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
        rf.set(qn(a), FONT)
    sz.set(qn("w:val"), str(size * 2))
    t.text = url
    rpr.append(rf), rpr.append(sz), r.append(rpr), r.append(t), h.append(r), par._p.append(h)
    return par


def fmt(par, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=0, indent=0.0, left=0.0, keep=False, line=None):
    f = par.paragraph_format
    f.alignment, f.space_before, f.space_after = align, Pt(before), Pt(after)
    f.first_line_indent, f.left_indent, f.keep_with_next = Inches(indent), Inches(left), keep
    f.line_spacing = line or 1.0
    f.widow_control = True
    return par


def columns(section, n, space=0.25):
    cols = section._sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        section._sectPr.append(cols)
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), str(int(space * 1440)))


def rule(cell, edges):
    tcPr = cell._element.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for e in edges:
        el = OxmlElement(f"w:{e}")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6"); el.set(qn("w:color"), "000000")
        b.append(el)
    tcPr.append(b)


def table(doc, num, title, head, rows, widths, note):
    cap = fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, before=8, keep=True)
    runs(cap, f"TABLE {num}", 8)
    cap2 = fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, after=3, keep=True)
    runs(cap2, title, 8, caps=True)
    t = doc.add_table(rows=len(rows) + 1, cols=len(head))
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    # a column is left-aligned as a whole if any body cell in it is long, so wrapped and short cells line up
    left = {ci for ci in range(len(head)) if ci == 0 or any(len(r[ci]) > 12 for r in rows)}
    for ri, row in enumerate([head] + rows):
        for ci, val in enumerate(row):
            c = t.cell(ri, ci)
            c.width = Inches(widths[ci])
            par = c.paragraphs[0]
            fmt(par, WD_ALIGN_PARAGRAPH.LEFT if ci in left else WD_ALIGN_PARAGRAPH.CENTER, before=1, after=1)
            runs(par, val, 8, bold=(ri == 0))
            par.paragraph_format.keep_with_next = ri < len(rows) or bool(note)
            tcm = c._element.get_or_add_tcPr()
            mar = OxmlElement("w:tcMar")
            for side in ("left", "right"):
                el = OxmlElement(f"w:{side}"); el.set(qn("w:w"), "40"); el.set(qn("w:type"), "dxa"); mar.append(el)
            tcm.append(mar)
            rule(c, ["top", "bottom"] if ri == 0 else ["bottom"] if ri == len(rows) else [])
    if note:
        runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.LEFT, before=2), note, 7)
    fmt(doc.add_paragraph(), after=4).paragraph_format.line_spacing = Pt(4)


def build():
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name, st.font.size = FONT, Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = Inches(0.75), Inches(1.0), Inches(0.625), Inches(0.625)

    runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, after=8, line=1.0), M.TITLE, 22)
    names = ", ".join(n for n, _ in M.AUTHORS[:-1]) + ", and " + M.AUTHORS[-1][0]
    runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, after=2), names, 11)
    runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, after=12), M.AFFILIATION, 9, italic=True)

    s2 = doc.add_section(WD_SECTION.CONTINUOUS)
    columns(s2, 2)

    a = fmt(doc.add_paragraph(), after=4, indent=0.14)
    runs(a, "Abstract", 9, bold=True, italic=True); runs(a, "—" + M.ABSTRACT, 9, bold=True)
    k = fmt(doc.add_paragraph(), after=6, indent=0.14)
    runs(k, "Index Terms", 9, bold=True, italic=True); runs(k, "—" + M.KEYWORDS + ".", 9, bold=True)

    h1n = h2n = 0
    for blk in M.blocks():
        kind = blk[0]
        if kind == "h1":
            h1n += 1; h2n = 0
            runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, before=9, after=4, keep=True), f"{ROMAN[h1n - 1]}. {blk[1]}", 10, caps=True)
        elif kind == "h2":
            h2n += 1
            runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.LEFT, before=6, after=3, keep=True), f"{chr(64 + h2n)}. {blk[1]}", 10, italic=True)
        elif kind == "p":
            runs(fmt(doc.add_paragraph(), indent=0.14), blk[1])
        elif kind == "list":
            for i, item in enumerate(blk[1], 1):
                label, rest = (item.split(". ", 1) if re.match(r"C\d+,", item) else (f"{i})", item))
                par = fmt(doc.add_paragraph(), left=0.14, after=1)
                if label.startswith("C"):
                    runs(par, label + ". ", italic=True); runs(par, rest)
                else:
                    runs(par, f"{label} {rest}")
        elif kind == "fig":
            _, fn, num, caption = blk
            par = fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, before=6, keep=True)
            par.add_run().add_picture(str(HERE / "figures" / fn), width=Inches(3.45))
            cap = fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.JUSTIFY, before=2, after=7)
            cap.paragraph_format.keep_together = True
            runs(cap, f"Fig. {num}.  {caption}", 8)
        elif kind == "table":
            _, num, title, head, rows, widths, note = blk
            table(doc, num, title, head, rows, widths, note)

    for title, text in (("Acknowledgment", M.ACK), ("Data and Code Availability", M.AVAIL), ("Author Contributions", M.CREDIT)):
        runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, before=9, after=4, keep=True), title, 10, caps=True)
        # an address gets its own line and is a real link, so it is never split and can be copied or clicked
        for chunk in text.split("\n"):
            if chunk.startswith("https://"):
                link(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.LEFT, left=0.14, keep=True), chunk)
            else:
                runs(fmt(doc.add_paragraph(), indent=0.14), chunk)
    runs(fmt(doc.add_paragraph(), WD_ALIGN_PARAGRAPH.CENTER, before=9, after=4, keep=True), "References", 10, caps=True)
    for i, key in enumerate(order, 1):
        par = fmt(doc.add_paragraph(), left=0.25, after=0)
        par.paragraph_format.first_line_indent = Inches(-0.25)
        runs(par, f"[{i}]\t{REFS[key]}", 8)
        par.paragraph_format.tab_stops.add_tab_stop(Inches(0.25))
    unused = sorted(set(REFS) - set(order))
    columns(doc.add_section(WD_SECTION.CONTINUOUS), 2)   # balances the two columns of the last page
    fmt(doc.paragraphs[-1], after=0, line=0.1)
    doc.save(DOCX)
    return len(order), unused


def to_pdf():
    import win32com.client
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible, word.DisplayAlerts = False, 0
    try:
        d = word.Documents.Open(str(DOCX))
        d.Repaginate()
        pages = d.ComputeStatistics(2)
        d.ExportAsFixedFormat(str(PDF), 17)
        d.Close(False)
        return pages
    finally:
        word.Quit()


if __name__ == "__main__":
    n, unused = build()
    print("references", n, "unused", unused)
    if "--no-word" not in sys.argv:
        print("pages", to_pdf())
