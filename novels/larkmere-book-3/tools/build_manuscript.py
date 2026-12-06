#!/usr/bin/env python3
"""Build the Keel and Comb manuscript files for KDP, straight from the chapter files.

Run from novels/larkmere-book-3:
    python3 -I tools/build_manuscript.py [--chapters chapters] [--out build]

Makes two files in the output folder:
    Keel_and_Comb_paperback_interior.pdf   6 x 9 inch interior for the KDP paperback (upload this as the manuscript)
    Keel_and_Comb.epub                     reflowable EPUB for the Kindle eBook

The chapter text is read from the files and never retyped. Nothing in chapters/ is changed.
The only changes made to the text on its way into the books are typographic: straight quotes
become curly quotes, *word* becomes italics, a line of three dashes becomes a scene break.

Needs: reportlab (pip install reportlab), optional pyphen for hyphenation, Liberation Serif fonts
(apt-get install fonts-liberation). The EPUB uses only the Python standard library.
"""
import argparse
import datetime
import json
import re
import sys
import uuid
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

BOOK = Path(__file__).resolve().parent.parent

NUMBER_WORDS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
                "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen",
                "Eighteen", "Nineteen", "Twenty", "Twenty-One", "Twenty-Two", "Twenty-Three",
                "Twenty-Four", "Twenty-Five", "Twenty-Six", "Twenty-Seven", "Twenty-Eight",
                "Twenty-Nine", "Thirty", "Thirty-One", "Thirty-Two", "Thirty-Three", "Thirty-Four",
                "Thirty-Five", "Thirty-Six", "Thirty-Seven", "Thirty-Eight", "Thirty-Nine", "Forty"]


# ---------------------------------------------------------------- text handling

def smart_quotes(s):
    """Straight quotes to curly quotes. Works on plain text (before any markup is added)."""
    out = []
    prev = ""
    for i, ch in enumerate(s):
        if ch == '"':
            out.append("“" if (prev == "" or prev.isspace() or prev in "([{—‘") else "”")
        elif ch == "'":
            nxt = s[i + 1] if i + 1 < len(s) else ""
            if prev == "" or prev.isspace() or prev in "([{—“":
                out.append("‘" if nxt.isalpha() or nxt in "“\"" else "’")
            else:
                out.append("’")
        else:
            out.append(ch)
        prev = ch
    return "".join(out)


def parse_chapter(text, number):
    """Return a list of blocks: ('p', text) or ('break', None). The first line comment is dropped."""
    text = text.replace("\r\n", "\n")
    lines = text.split("\n")
    if lines and lines[0].lstrip().startswith("<!--"):
        lines = lines[1:]
    body = "\n".join(lines).strip("\n")
    blocks = []
    for para in re.split(r"\n\s*\n", body):
        para = para.strip()
        if not para:
            continue
        if re.fullmatch(r"-{3,}|\*{3,}|\* \* \*", para):
            blocks.append(("break", None))
        else:
            blocks.append(("p", " ".join(x.strip() for x in para.split("\n"))))
    return blocks


def inline_markup(raw, mode):
    """raw is plain text with optional *italic* spans. mode 'rl' (reportlab) or 'xhtml'."""
    raw = smart_quotes(raw)
    raw = escape(raw)
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", raw)


def load_book(chapters_dir):
    cfg = json.loads((BOOK / "book_config.json").read_text(encoding="utf-8"))
    files = sorted(Path(chapters_dir).glob("chapter_*.md"))
    if not files:
        raise SystemExit("no chapter files found in %s" % chapters_dir)
    chapters = []
    for f in files:
        n = int(re.search(r"chapter_(\d+)\.md", f.name).group(1))
        chapters.append((n, parse_chapter(f.read_text(encoding="utf-8"), n)))
    for want, (n, _) in enumerate(chapters, start=1):
        if n != want:
            raise SystemExit("chapter order broken: expected chapter %d, found %d" % (want, n))
    return cfg, chapters


def copyright_lines(cfg):
    year = str(cfg.get("copyright_year") or datetime.date.today().year)
    author = cfg["author"]
    return [
        "Copyright © %s %s" % (year, author),
        "All rights reserved.",
        "No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form "
        "or by any means without the written permission of the author, except for brief quotations in "
        "reviews.",
        "This is a work of fiction. Names, characters, places and events are products of the author's "
        "imagination or are used fictitiously. Any resemblance to actual persons, living or dead, or to "
        "actual events or places is coincidental.",
        "Published by %s" % cfg.get("publisher", ""),
        "First edition",
    ]


# ---------------------------------------------------------------- EPUB

EPUB_CSS = """\
body { font-family: serif; line-height: 1.4; margin: 0 4%; }
h1.chapter { font-size: 1.3em; text-align: center; font-weight: normal; letter-spacing: 0.15em;
  text-transform: uppercase; margin: 3em 0 2em 0; page-break-before: always; }
p { margin: 0; text-indent: 1.3em; text-align: justify; }
p.first, p.afterbreak { text-indent: 0; }
p.scenebreak { text-align: center; text-indent: 0; margin: 1.2em 0; }
div.title { text-align: center; margin-top: 25%; }
div.title h1 { font-size: 2.2em; font-weight: normal; letter-spacing: 0.1em; margin: 0 0 0.4em 0; }
div.title p { text-align: center; text-indent: 0; margin: 0.6em 0; }
div.copy p { text-indent: 0; margin: 0 0 0.9em 0; font-size: 0.85em; text-align: left; }
"""


def xhtml(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            '<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            'xml:lang="en" lang="en">\n<head><meta charset="utf-8"/><title>%s</title>'
            '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body>\n%s\n</body>\n</html>\n'
            % (escape(title), body))


def build_epub(cfg, chapters, out_path, cover_path=None):
    title, author = cfg["title"], cfg["author"]
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "voxel/%s/%s" % (cfg.get("book_id", title), author)))
    items = []   # (id, href, media-type, properties)
    spine = []
    files = {}

    files["OEBPS/style.css"] = EPUB_CSS
    items.append(("css", "style.css", "text/css", ""))

    cover_name = None
    if cover_path and Path(cover_path).exists():
        ext = Path(cover_path).suffix.lower().lstrip(".")
        mt = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png"}.get(ext)
        if mt:
            cover_name = "cover." + ("jpg" if ext == "jpeg" else ext)
            files["OEBPS/" + cover_name] = Path(cover_path).read_bytes()
            items.append(("cover-image", cover_name, mt, "cover-image"))
            files["OEBPS/cover.xhtml"] = xhtml(title, '<div style="text-align:center"><img src="%s" alt="Cover" '
                                               'style="max-width:100%%;height:auto"/></div>' % cover_name)
            items.append(("cover", "cover.xhtml", "application/xhtml+xml", ""))
            spine.append("cover")

    files["OEBPS/title.xhtml"] = xhtml(title, '<div class="title"><h1>%s</h1><p>%s</p><p>%s</p><p>%s</p></div>' % (
        escape(title), escape(cfg.get("series", "") + ", Book " + _word(cfg.get("book_number", 3))
                              if cfg.get("series") else ""),
        escape(author), escape(cfg.get("publisher", ""))))
    items.append(("title", "title.xhtml", "application/xhtml+xml", ""))
    spine.append("title")

    cl = copyright_lines(cfg)
    files["OEBPS/copyright.xhtml"] = xhtml("Copyright", '<div class="copy">%s</div>' % "".join(
        "<p>%s</p>" % escape(smart_quotes(x)) for x in cl))
    items.append(("copyright", "copyright.xhtml", "application/xhtml+xml", ""))
    spine.append("copyright")

    nav_entries = []
    for n, blocks in chapters:
        parts = ['<h1 class="chapter" id="c%d">Chapter %s</h1>' % (n, NUMBER_WORDS[n])]
        first = True
        after_break = False
        for kind, txt in blocks:
            if kind == "break":
                parts.append('<p class="scenebreak">* * *</p>')
                after_break = True
                continue
            cls = "first" if first else ("afterbreak" if after_break else "")
            parts.append('<p%s>%s</p>' % (' class="%s"' % cls if cls else "", inline_markup(txt, "xhtml")))
            first = False
            after_break = False
        href = "chapter_%02d.xhtml" % n
        files["OEBPS/" + href] = xhtml("Chapter %s" % NUMBER_WORDS[n], "\n".join(parts))
        items.append(("ch%02d" % n, href, "application/xhtml+xml", ""))
        spine.append("ch%02d" % n)
        nav_entries.append((href, "Chapter %s" % NUMBER_WORDS[n]))

    nav_body = ('<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>%s</ol></nav>' %
                "".join('<li><a href="%s">%s</a></li>' % (h, escape(t)) for h, t in nav_entries))
    files["OEBPS/nav.xhtml"] = xhtml("Contents", nav_body)
    items.append(("nav", "nav.xhtml", "application/xhtml+xml", "nav"))

    ncx_points = "".join(
        '<navPoint id="np%d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s"/></navPoint>'
        % (i, i, escape(t), h) for i, (h, t) in enumerate(nav_entries, start=1))
    files["OEBPS/toc.ncx"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        '<head><meta name="dtb:uid" content="%s"/></head><docTitle><text>%s</text></docTitle><navMap>%s</navMap></ncx>'
        % (uid, escape(title), ncx_points))
    items.append(("ncx", "toc.ncx", "application/x-dtbncx+xml", ""))

    manifest = "".join('<item id="%s" href="%s" media-type="%s"%s/>' % (
        i, h, m, (' properties="%s"' % p) if p else "") for i, h, m, p in items)
    spine_xml = "".join('<itemref idref="%s"/>' % s for s in spine)
    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cover_meta = '<meta name="cover" content="cover-image"/>' if cover_name else ""
    files["OEBPS/content.opf"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        '<dc:identifier id="bookid">%s</dc:identifier><dc:title>%s</dc:title><dc:creator>%s</dc:creator>'
        '<dc:language>en</dc:language><dc:publisher>%s</dc:publisher>'
        '<meta property="dcterms:modified">%s</meta>%s</metadata>'
        '<manifest>%s</manifest><spine toc="ncx">%s</spine></package>'
        % (uid, escape(title), escape(author), escape(cfg.get("publisher", "")), modified, cover_meta,
           manifest, spine_xml))
    files["META-INF/container.xml"] = (
        '<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
        '</rootfiles></container>')

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for name, data in files.items():
            z.writestr(name, data, compress_type=zipfile.ZIP_DEFLATED)
    return len(chapters)


def _word(n):
    return {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}.get(int(n), str(n))


# ---------------------------------------------------------------- PDF

def find_fonts():
    base = [Path("/usr/share/fonts/truetype/liberation"), Path("/usr/share/fonts/liberation"),
            Path("/usr/share/fonts/truetype/liberation2")]
    for d in base:
        reg = d / "LiberationSerif-Regular.ttf"
        if reg.exists():
            return {"r": d / "LiberationSerif-Regular.ttf", "i": d / "LiberationSerif-Italic.ttf",
                    "b": d / "LiberationSerif-Bold.ttf", "bi": d / "LiberationSerif-BoldItalic.ttf"}
    dj = Path("/usr/share/fonts/truetype/dejavu")
    if (dj / "DejaVuSerif.ttf").exists():
        return {"r": dj / "DejaVuSerif.ttf", "i": dj / "DejaVuSerif-Italic.ttf",
                "b": dj / "DejaVuSerif-Bold.ttf", "bi": dj / "DejaVuSerif-BoldItalic.ttf"}
    raise SystemExit("no serif font found (install fonts-liberation)")


def build_pdf(cfg, chapters, out_path):
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, NextPageTemplate, PageBreak,
                                    PageTemplate, Paragraph, Spacer)

    PT = 72.0
    W, H = 6 * PT, 9 * PT
    INSIDE, OUTSIDE, TOP, BOTTOM = 0.75 * PT, 0.625 * PT, 0.75 * PT, 0.75 * PT
    title, author = cfg["title"], cfg["author"]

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

    base = dict(fontName="Body", fontSize=11, leading=14.6, alignment=TA_JUSTIFY, allowWidows=0,
                allowOrphans=0, **hyph)
    st_first = ParagraphStyle("first", firstLineIndent=0, **base)
    st_body = ParagraphStyle("body", firstLineIndent=15, **base)
    st_center = ParagraphStyle("center", parent=st_first, alignment=TA_CENTER, firstLineIndent=0)
    st_break = ParagraphStyle("break", parent=st_center, spaceBefore=9, spaceAfter=9)
    st_chnum = ParagraphStyle("chnum", fontName="Body", fontSize=15, leading=20, alignment=TA_CENTER,
                              spaceAfter=26, textColor="black")
    st_title = ParagraphStyle("t", fontName="Body", fontSize=30, leading=36, alignment=TA_CENTER)
    st_sub = ParagraphStyle("s", fontName="Body-Italic", fontSize=12, leading=18, alignment=TA_CENTER)
    st_auth = ParagraphStyle("a", fontName="Body", fontSize=17, leading=22, alignment=TA_CENTER)
    st_small = ParagraphStyle("c", fontName="Body", fontSize=9, leading=12.5, alignment=0, spaceAfter=7,
                              **({} if not hyph else {}))

    class ChapterHead(Flowable):
        def __init__(self, n):
            super().__init__()
            self.n = n
            self.chapter = n

        def wrap(self, aw, ah):
            return aw, 0.01

        def draw(self):
            pass

    class BlankMarker(Flowable):
        def __init__(self):
            super().__init__()
            self.blank = True

        def wrap(self, aw, ah):
            return aw, 0.01

        def draw(self):
            pass

    class Doc(BaseDocTemplate):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self.starts = {}        # chapter -> page
            self.special = set()    # pages with no running head (front matter, blank, chapter openers)
            self.last_page_with_text = 0

        def handle_pageBegin(self):
            # the template picked here is the one applied to the page about to start
            nxt = "even" if (self.page + 1) % 2 == 1 else "odd"
            self._handle_nextPageTemplate(nxt)
            super().handle_pageBegin()

        def afterFlowable(self, fl):
            if getattr(fl, "chapter", None):
                self.starts[fl.chapter] = self.page
                self.special.add(self.page)
            if getattr(fl, "blank", False):
                self.special.add(self.page)

    def head_foot(canv, doc):
        # running head and page number on text pages only (not front matter, blanks or chapter openers)
        p = doc.page
        if p in doc.special:
            return
        canv.saveState()
        canv.setFont("Body", 9)
        canv.setFillGray(0.25)
        canv.drawCentredString(W / 2, H - 0.45 * PT, author if p % 2 == 0 else title)
        canv.drawCentredString(W / 2, 0.42 * PT, str(p))
        canv.restoreState()

    def make_doc(path, blanks_before):
        doc = Doc(str(path), pagesize=(W, H), title=title, author=author, subject=cfg.get("series", ""),
                  creator="build_manuscript.py", leftMargin=OUTSIDE, rightMargin=INSIDE, topMargin=TOP,
                  bottomMargin=BOTTOM)
        doc.front_pages = 0
        doc.blank_pages = set()
        fr_odd = Frame(INSIDE, BOTTOM, W - INSIDE - OUTSIDE, H - TOP - BOTTOM, id="fo", leftPadding=0,
                       rightPadding=0, topPadding=0, bottomPadding=0)
        fr_even = Frame(OUTSIDE, BOTTOM, W - INSIDE - OUTSIDE, H - TOP - BOTTOM, id="fe", leftPadding=0,
                        rightPadding=0, topPadding=0, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="odd", frames=[fr_odd], onPageEnd=head_foot),
                              PageTemplate(id="even", frames=[fr_even], onPageEnd=head_foot)])
        story = []
        # half title (page 1, odd), blank (2), title page (3), copyright (4), blank (5)
        story += [BlankMarker(), Spacer(1, 2.6 * PT), Paragraph(escape(title), st_title), PageBreak()]
        story += [BlankMarker(), PageBreak()]
        story += [BlankMarker(), Spacer(1, 1.9 * PT), Paragraph(escape(title), st_title), Spacer(1, 14),
                  Paragraph(escape("%s, Book %s" % (cfg.get("series", ""), _word(cfg.get("book_number", 3)))),
                            st_sub), Spacer(1, 1.6 * PT), Paragraph(escape(author), st_auth), Spacer(1, 10),
                  Paragraph(escape(cfg.get("publisher", "")), st_sub), PageBreak()]
        story += [BlankMarker(), Spacer(1, 4.3 * PT)]
        for x in copyright_lines(cfg):
            story.append(Paragraph(escape(smart_quotes(x)), st_small))
        story += [PageBreak()]
        front = 4
        for n, blocks in chapters:
            if n in blanks_before:
                story += [BlankMarker(), PageBreak()]
            story += [ChapterHead(n), Spacer(1, 1.5 * PT), Paragraph("Chapter %s" % NUMBER_WORDS[n], st_chnum)]
            first, after_break = True, False
            for kind, txt in blocks:
                if kind == "break":
                    story.append(Paragraph("* * *", st_break))
                    after_break = True
                    continue
                style = st_first if (first or after_break) else st_body
                story.append(Paragraph(inline_markup(txt, "rl"), style))
                first = after_break = False
            if n != chapters[-1][0]:
                story.append(PageBreak())
        return doc, story, front

    def run(path, blanks_before):
        doc, story, front = make_doc(path, blanks_before)
        doc.front_pages = front
        from reportlab.pdfgen.canvas import Canvas

        def canvasmaker(*args, **kw):
            # start every page in the embedded body font so no unembedded default font is referenced
            kw.update(initialFontName="Body", initialFontSize=11, initialLeading=14.6)
            return Canvas(*args, **kw)

        doc.build(story, canvasmaker=canvasmaker)
        return doc

    # pass 1: lay the book out with no blank pages to learn where each chapter starts
    tmp = out_path.with_suffix(".pass1.pdf")
    doc1 = run(tmp, set())
    tmp.unlink(missing_ok=True)
    # every chapter must open on a right-hand (odd) page: add a blank page before any that would not
    blanks, shift = set(), 0
    for n, _ in chapters:
        page = doc1.starts[n] + shift
        if page % 2 == 0:
            blanks.add(n)
            shift += 1
    # pass 2: the real file
    run(out_path, blanks)
    return blanks


def finalize_pdf(path_in, path_out):
    """KDP rounds the page count up to an even number; do it here so the file is exactly what prints."""
    from pypdf import PdfReader, PdfWriter
    r = PdfReader(str(path_in))
    w = PdfWriter()
    for p in r.pages:
        w.add_page(p)
    if len(r.pages) % 2 == 1:
        w.add_blank_page(width=432, height=648)
    w.add_metadata({"/Producer": "", "/Creator": "", "/Title": "", "/Author": ""})
    with open(path_out, "wb") as f:
        w.write(f)
    return len(w.pages)


def verify_pdf(path):
    """Fail loudly if the file breaks a KDP rule we can test: page size, even page count, embedded fonts."""
    from pypdf import PdfReader
    r = PdfReader(str(path))
    problems = []
    if len(r.pages) % 2:
        problems.append("odd page count")
    for i, page in enumerate(r.pages, start=1):
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        if abs(w - 432) > 0.5 or abs(h - 648) > 0.5:
            problems.append("page %d is %.1f x %.1f points, not 432 x 648 (6 x 9 in)" % (i, w, h))
        fonts = (page.get("/Resources") or {}).get("/Font") or {}
        for name, ref in fonts.items():
            fd = ref.get_object().get("/FontDescriptor")
            if fd is None or not any(k in fd.get_object() for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                problems.append("page %d: font %s is not embedded" % (i, name))
        if "/Annots" in page:
            problems.append("page %d has annotations" % i)
    if r.outline:
        problems.append("file has bookmarks")
    if problems:
        raise SystemExit("PDF CHECK FAILED:\n  " + "\n  ".join(sorted(set(problems))[:20]))
    print("PDF check passed: %d pages, all 432 x 648 points, fonts embedded, no bookmarks or annotations"
          % len(r.pages))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default=str(BOOK / "chapters"))
    ap.add_argument("--out", default=str(BOOK / "build"))
    ap.add_argument("--only", default="", choices=["", "pdf", "epub"])
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cfg, chapters = load_book(a.chapters)
    words = sum(len(t.split()) for _, bl in chapters for k, t in bl if k == "p")
    print("chapters: %d   words: %d" % (len(chapters), words))
    if a.only in ("", "epub"):
        cover = (cfg.get("cover") or {}).get("front_art_path")
        cover_path = (BOOK / cover) if cover else None
        build_epub(cfg, chapters, out / "Keel_and_Comb.epub", cover_path)
        print("wrote", out / "Keel_and_Comb.epub")
    if a.only in ("", "pdf"):
        raw = out / "Keel_and_Comb_paperback_interior.raw.pdf"
        build_pdf(cfg, chapters, raw)
        final = out / "Keel_and_Comb_paperback_interior.pdf"
        pages = finalize_pdf(raw, final)
        raw.unlink(missing_ok=True)
        verify_pdf(final)
        band = ("24-150: inside 0.375 in" if pages <= 150 else "151-300: inside 0.5 in" if pages <= 300 else
                "301-500: inside 0.625 in" if pages <= 500 else "501-700: inside 0.75 in")
        print("wrote", final, "pages:", pages, "(KDP minimum gutter for this page count, %s; this file uses 0.75 in)"
              % band)


if __name__ == "__main__":
    main()
