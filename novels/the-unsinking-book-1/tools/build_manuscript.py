#!/usr/bin/env python3
"""Build the Book 1 KDP paperback interior (6 x 9 in PDF) straight from the chapter files.

Run from novels/the-unsinking-book-1:
    python3 -I tools/build_manuscript.py [--chapters chapters] [--out build]

Follows novels/KDP_MANUSCRIPT_STANDARDS.md:
  front matter: half-title (title only), blank, title page (title, author, Voxel Publications at the bottom,
  no "A Novel", no subtitle), copyright page (text block at the bottom, left-aligned), Contents with page
  numbers, then Chapter One on page 1 (a right-hand page).
  body: page numbers bottom centre, running heads (author on even pages, title on odd pages), no head on
  chapter-opening pages, each chapter on a new right-hand page.

The chapter text is read from the files and never retyped. Nothing in chapters/ is changed. The only
changes made on the way in are typographic: straight quotes become curly quotes and *word* becomes italics.

Needs: reportlab, pypdf, Liberation Serif fonts. pyphen is optional (hyphenation).
"""
import argparse
import datetime
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

BOOK = Path(__file__).resolve().parent.parent

NUMBER_WORDS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
                "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen",
                "Eighteen", "Nineteen", "Twenty", "Twenty-One", "Twenty-Two", "Twenty-Three",
                "Twenty-Four", "Twenty-Five", "Twenty-Six", "Twenty-Seven", "Twenty-Eight",
                "Twenty-Nine", "Thirty", "Thirty-One", "Thirty-Two", "Thirty-Three", "Thirty-Four",
                "Thirty-Five", "Thirty-Six", "Thirty-Seven", "Thirty-Eight", "Thirty-Nine", "Forty"]

PT = 72.0
W, H = 6 * PT, 9 * PT
INSIDE, OUTSIDE, TOP, BOTTOM = 0.75 * PT, 0.625 * PT, 0.75 * PT, 0.75 * PT


def smart_quotes(s):
    out, prev = [], ""
    for i, ch in enumerate(s):
        if ch == '"':
            out.append("\u201c" if (prev == "" or prev.isspace() or prev in "([{\u2014\u2018") else "\u201d")
        elif ch == "'":
            nxt = s[i + 1] if i + 1 < len(s) else ""
            if prev == "" or prev.isspace() or prev in "([{\u2014\u201c":
                out.append("\u2018" if nxt.isalpha() or nxt in "\u201c\"" else "\u2019")
            else:
                out.append("\u2019")
        else:
            out.append(ch)
        prev = ch
    return "".join(out)


def markup(raw):
    raw = escape(smart_quotes(raw))
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", raw)


def parse_chapter(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    lines = text.split("\n")
    m = re.match(r"#\s*Chapter\s+(\d+):\s*(.+)$", lines[0].strip())
    if not m:
        raise SystemExit("%s: first line is not '# Chapter N: Title'" % path.name)
    number, title = int(m.group(1)), m.group(2).strip()
    body = "\n".join(lines[1:]).strip("\n")
    paras = []
    for para in re.split(r"\n\s*\n", body):
        para = para.strip()
        if not para:
            continue
        if re.fullmatch(r"-{3,}|\*{3,}|\* \* \*", para):
            paras.append(("break", None))
        else:
            paras.append(("p", " ".join(x.strip() for x in para.split("\n"))))
    return number, title, paras


def load_book(chapters_dir):
    cfg = json.loads((BOOK / "book_config.json").read_text(encoding="utf-8"))
    files = sorted(Path(chapters_dir).glob("chapter_*.md"))
    if not files:
        raise SystemExit("no chapter files found in %s" % chapters_dir)
    chapters = [parse_chapter(f) for f in files]
    for want, (n, _, _) in enumerate(chapters, start=1):
        if n != want:
            raise SystemExit("chapter order broken: expected %d, found %d" % (want, n))
    return cfg, chapters


def copyright_lines(cfg):
    year = str(cfg.get("copyright_year") or datetime.date.today().year)
    return [
        "Copyright \u00a9 %s %s" % (year, cfg["author"]),
        "All rights reserved.",
        "No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form "
        "or by any means without the written permission of the author, except for brief quotations in "
        "reviews.",
        "This is a work of fiction. Names, characters, places and events are products of the author's "
        "imagination or are used fictitiously. Any resemblance to actual persons, living or dead, or to "
        "actual events or places is coincidental.",
        "Published by %s" % cfg["publisher"],
        "First edition",
    ]


def find_fonts():
    for d in [Path("/usr/share/fonts/truetype/liberation"), Path("/usr/share/fonts/liberation"),
              Path("/usr/share/fonts/truetype/liberation2")]:
        if (d / "LiberationSerif-Regular.ttf").exists():
            return {"r": d / "LiberationSerif-Regular.ttf", "i": d / "LiberationSerif-Italic.ttf",
                    "b": d / "LiberationSerif-Bold.ttf", "bi": d / "LiberationSerif-BoldItalic.ttf"}
    raise SystemExit("Liberation Serif fonts not found (apt-get install fonts-liberation)")


def build(cfg, chapters, out_dir):
    from pypdf import PdfReader, PdfWriter
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, PageBreak, PageTemplate,
                                    Paragraph, Spacer)

    title, author, publisher = cfg["title"], cfg["author"], cfg["publisher"]
    title_display = "<br/>".join(escape(x) for x in cfg.get("title_lines", [title]))
    ft = find_fonts()
    pdfmetrics.registerFont(TTFont("Body", str(ft["r"])))
    pdfmetrics.registerFont(TTFont("Body-Italic", str(ft["i"])))
    pdfmetrics.registerFont(TTFont("Body-Bold", str(ft["b"])))
    pdfmetrics.registerFont(TTFont("Body-BoldItalic", str(ft["bi"])))
    pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold", italic="Body-Italic",
                                  boldItalic="Body-BoldItalic")
    hyph = {}
    try:
        import pyphen  # noqa: F401
        hyph = {"hyphenationLang": "en_US", "hyphenationMinWordLength": 6}
    except Exception:
        pass

    base = dict(fontName="Body", fontSize=11, leading=14.2, alignment=TA_JUSTIFY, allowWidows=0,
                allowOrphans=0, **hyph)
    st_first = ParagraphStyle("first", firstLineIndent=0, **base)
    st_body = ParagraphStyle("body", firstLineIndent=15, **base)
    st_center = ParagraphStyle("center", parent=st_first, alignment=TA_CENTER)
    st_break = ParagraphStyle("brk", parent=st_center, spaceBefore=9, spaceAfter=9)
    st_chnum = ParagraphStyle("chnum", fontName="Body", fontSize=14, leading=18, alignment=TA_CENTER,
                              spaceAfter=6)
    st_chtitle = ParagraphStyle("chtitle", fontName="Body-Italic", fontSize=15, leading=19,
                                alignment=TA_CENTER, spaceAfter=26)

    # ------------------------------------------------------------ body (page 1 = Chapter One)
    class ChapterMark(Flowable):
        def __init__(self, n):
            super().__init__()
            self.chapter = n

        def wrap(self, aw, ah):
            return aw, 0.01

        def draw(self):
            pass

    class BlankMark(Flowable):
        blank = True

        def wrap(self, aw, ah):
            return aw, 0.01

        def draw(self):
            pass

    class Doc(BaseDocTemplate):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self.starts, self.openers, self.blanks = {}, set(), set()

        def handle_pageBegin(self):
            # reportlab applies the template chosen here to the NEXT page (page 1 uses the first
            # template, "odd"), so choose for page + 1: recto pages get the wide inside margin.
            self._handle_nextPageTemplate("even" if (self.page + 1) % 2 == 1 else "odd")
            super().handle_pageBegin()

        def afterFlowable(self, fl):
            if getattr(fl, "chapter", None):
                self.starts[fl.chapter] = self.page
                self.openers.add(self.page)
            if getattr(fl, "blank", False):
                self.blanks.add(self.page)

    def head_foot(canv, doc):
        p = doc.page
        if p in doc.blanks:
            return
        canv.saveState()
        canv.setFont("Body", 9)
        canv.setFillGray(0.25)
        if p not in doc.openers:
            canv.drawCentredString(W / 2, H - 0.45 * PT, author if p % 2 == 0 else title)
        canv.drawCentredString(W / 2, 0.42 * PT, str(p))
        canv.restoreState()

    def canvasmaker(*args, **kw):
        kw.update(initialFontName="Body", initialFontSize=11, initialLeading=14.2)
        return Canvas(*args, **kw)

    def body_story(blank_before):
        story = []
        for n, ctitle, paras in chapters:
            if n in blank_before:
                story += [BlankMark(), PageBreak()]
            story += [ChapterMark(n), Spacer(1, 1.5 * PT),
                      Paragraph("Chapter %s" % NUMBER_WORDS[n], st_chnum),
                      Paragraph(markup(ctitle), st_chtitle)]
            first, after_break = True, False
            for kind, txt in paras:
                if kind == "break":
                    story.append(Paragraph("* * *", st_break))
                    after_break = True
                    continue
                story.append(Paragraph(markup(txt), st_first if (first or after_break) else st_body))
                first = after_break = False
            if n != chapters[-1][0]:
                story.append(PageBreak())
        return story

    def run_body(path, blank_before):
        doc = Doc(str(path), pagesize=(W, H), title=title, author=author, leftMargin=OUTSIDE,
                  rightMargin=INSIDE, topMargin=TOP, bottomMargin=BOTTOM)
        fw, fh = W - INSIDE - OUTSIDE, H - TOP - BOTTOM
        fo = Frame(INSIDE, BOTTOM, fw, fh, id="fo", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        fe = Frame(OUTSIDE, BOTTOM, fw, fh, id="fe", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="odd", frames=[fo], onPageEnd=head_foot),
                              PageTemplate(id="even", frames=[fe], onPageEnd=head_foot)])
        doc.build(body_story(blank_before), canvasmaker=canvasmaker)
        return doc

    out_dir.mkdir(parents=True, exist_ok=True)
    tmp1 = out_dir / "_body1.pdf"
    d1 = run_body(tmp1, set())
    tmp1.unlink(missing_ok=True)
    blanks, shift = set(), 0
    for n, _, _ in chapters:
        if (d1.starts[n] + shift) % 2 == 0:
            blanks.add(n)
            shift += 1
    body_pdf = out_dir / "_body.pdf"
    d2 = run_body(body_pdf, blanks)
    starts = d2.starts
    for n in starts:
        assert starts[n] % 2 == 1, "chapter %d does not open on a right-hand page" % n

    # ------------------------------------------------------------ front matter
    def run_front(path, page_numbers):
        st_title = ParagraphStyle("t", fontName="Body", fontSize=30, leading=36, alignment=TA_CENTER)
        st_auth = ParagraphStyle("a", fontName="Body", fontSize=17, leading=22, alignment=TA_CENTER)
        st_pub = ParagraphStyle("p", fontName="Body-Italic", fontSize=12, leading=16, alignment=TA_CENTER)
        st_small = ParagraphStyle("c", fontName="Body", fontSize=9, leading=12.5, alignment=TA_LEFT, spaceAfter=7)
        st_toch = ParagraphStyle("toch", fontName="Body", fontSize=14, leading=18, alignment=TA_CENTER,
                                 spaceAfter=14)
        st_toc = ParagraphStyle("toc", fontName="Body", fontSize=9.2, leading=10.8, alignment=TA_LEFT)

        class Doc2(BaseDocTemplate):
            def handle_pageBegin(self):
                super().handle_pageBegin()

        d = Doc2(str(path), pagesize=(W, H), title=title, author=author, leftMargin=OUTSIDE,
                 rightMargin=INSIDE, topMargin=TOP, bottomMargin=BOTTOM)
        fw, fh = W - INSIDE - OUTSIDE, H - TOP - BOTTOM
        mk = lambda fid, x, y, h: Frame(x, y, fw, h, id=fid, leftPadding=0, rightPadding=0, topPadding=0,
                                        bottomPadding=0)
        # recto pages (1, 3, 5, ...) use the inside margin on the left; verso use the outside margin
        d.addPageTemplates([
            PageTemplate(id="full_r", frames=[mk("a", INSIDE, BOTTOM, fh)]),
            PageTemplate(id="full_v", frames=[mk("b", OUTSIDE, BOTTOM, fh)]),
            PageTemplate(id="copy_v", frames=[mk("c", OUTSIDE, BOTTOM, fh)]),
        ])
        from reportlab.platypus import NextPageTemplate
        story = []
        # 1 half-title (recto), 2 blank (verso), 3 title page (recto), 4 copyright (verso), 5.. contents (recto)
        story += [NextPageTemplate("full_v"), Spacer(1, 2.7 * PT), Paragraph(title_display, st_title), PageBreak()]
        story += [NextPageTemplate("full_r"), Spacer(1, 1), PageBreak()]
        from reportlab.platypus import Table, TableStyle
        top = [Spacer(1, 2.1 * PT), Paragraph(title_display, st_title), Spacer(1, 1.5 * PT),
               Paragraph(escape(author), st_auth)]
        tp = Table([[top], [Paragraph(escape(publisher), st_pub)]], colWidths=[fw], rowHeights=[fh - 20, 20])
        tp.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), "Body"), ("VALIGN", (0, 0), (0, 0), "TOP"),
                                ("VALIGN", (0, 1), (0, 1), "BOTTOM"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        story += [tp, NextPageTemplate("copy_v"), PageBreak()]
        from reportlab.platypus import Table, TableStyle
        cp = Table([[[Paragraph(escape(smart_quotes(x)), st_small) for x in copyright_lines(cfg)]]],
                   colWidths=[fw], rowHeights=[fh])
        cp.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), "Body"), ("VALIGN", (0, 0), (0, 0), "BOTTOM"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        story.append(cp)
        story += [NextPageTemplate("full_r"), PageBreak()]
        story += [Spacer(1, 0.35 * PT), Paragraph("Contents", st_toch)]
        from reportlab.platypus import Table, TableStyle
        rows = []
        for n, ctitle, _ in chapters:
            rows.append([Paragraph(escape("Chapter %s" % NUMBER_WORDS[n]), st_toc),
                         Paragraph(markup(ctitle), st_toc),
                         Paragraph(str(page_numbers.get(n, 0)), ParagraphStyle("n", parent=st_toc, alignment=2))])
        tbl = Table(rows, colWidths=[1.5 * PT, fw - 1.5 * PT - 0.5 * PT, 0.5 * PT])
        tbl.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), "Body"), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0.45),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 0.45)]))
        story.append(tbl)
        d.build(story, canvasmaker=canvasmaker)

    front_pdf = out_dir / "_front.pdf"
    run_front(front_pdf, starts)
    front_pages = len(PdfReader(str(front_pdf)).pages)

    # ------------------------------------------------------------ merge, pad, verify
    w = PdfWriter()
    for p in PdfReader(str(front_pdf)).pages:
        w.add_page(p)
    if front_pages % 2 == 1:               # Chapter One must be a right-hand page
        w.add_blank_page(width=W, height=H)
    front_total = len(w.pages)
    for p in PdfReader(str(body_pdf)).pages:
        w.add_page(p)
    if len(w.pages) % 2 == 1:              # KDP prints an even page count
        w.add_blank_page(width=W, height=H)
    final = out_dir / ("%s_paperback_interior.pdf" % re.sub(r"[^A-Za-z0-9]+", "_", title).strip("_"))
    w.add_metadata({"/Title": title, "/Author": author})
    with open(final, "wb") as f:
        w.write(f)
    for t in (front_pdf, body_pdf):
        t.unlink(missing_ok=True)
    return final, front_total, starts, blanks


def verify_pdf(path, front_total, starts):
    from pypdf import PdfReader
    r = PdfReader(str(path))
    problems = []
    if len(r.pages) % 2:
        problems.append("odd page count")
    for i, page in enumerate(r.pages, start=1):
        pw, ph = float(page.mediabox.width), float(page.mediabox.height)
        if abs(pw - 432) > 0.5 or abs(ph - 648) > 0.5:
            problems.append("page %d is %.1f x %.1f, not 432 x 648" % (i, pw, ph))
        fonts = (page.get("/Resources") or {}).get("/Font") or {}
        for name, ref in fonts.items():
            fd = ref.get_object().get("/FontDescriptor")
            if fd is None or not any(k in fd.get_object() for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                problems.append("page %d: font %s not embedded" % (i, name))
    if (front_total + 1) % 2 == 0:
        problems.append("Chapter One is not on a right-hand page")
    if problems:
        raise SystemExit("PDF CHECK FAILED:\n  " + "\n  ".join(sorted(set(problems))[:20]))
    print("PDF check passed: %d pages, all 6 x 9 in, fonts embedded; front matter %d pages; "
          "Chapter One on page 1 = PDF page %d" % (len(r.pages), front_total, front_total + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default=str(BOOK / "chapters"))
    ap.add_argument("--out", default=str(BOOK / "build"))
    a = ap.parse_args()
    cfg, chapters = load_book(a.chapters)
    words = sum(len(t.split()) for _, _, ps in chapters for k, t in ps if k == "p")
    print("chapters: %d   words: %d" % (len(chapters), words))
    final, front_total, starts, blanks = build(cfg, chapters, Path(a.out))
    verify_pdf(final, front_total, starts)
    print("wrote", final)
    print("chapter start pages (body numbering):", dict(sorted(starts.items())))
    print("blank pages added before chapters:", sorted(blanks))


if __name__ == "__main__":
    main()
