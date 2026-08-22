# -*- coding: utf-8 -*-
"""
GYMBRO.TREN0 — shared PDF brand kit
Edit BRAND_NAME, TAGLINE, WEBSITE, SOCIAL below to rebrand every PDF at once.
"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, NextPageTemplate, HRFlowable, ListFlowable, ListItem, KeepTogether
)
from reportlab.pdfgen import canvas as pdfcanvas

# ---------------------------------------------------------------------------
# EDIT THESE TO REBRAND
# ---------------------------------------------------------------------------
BRAND_NAME = "GYMBRO.TREN0"
TAGLINE = "Train with purpose."
WEBSITE = "gymbrotren0.com"
SOCIAL = "@gymbro.tren0 on TikTok"

# ---------------------------------------------------------------------------
# COLORS
# ---------------------------------------------------------------------------
INK = colors.HexColor("#0D0E10")       # near-black background (cover only)
CARD = colors.HexColor("#17181B")      # dark card
PAPER = colors.HexColor("#FAF9F6")     # off-white interior page
CHARCOAL = colors.HexColor("#212226")  # body text
MUTED = colors.HexColor("#6B6D74")     # secondary text
ACCENT = colors.HexColor("#FF5C1A")    # signal orange
ACCENT_DIM = colors.HexColor("#FFE1D0")
STEEL = colors.HexColor("#3E5C76")     # cool secondary accent
LINE = colors.HexColor("#DDD9D0")
WHITE = colors.HexColor("#FFFFFF")

# ---------------------------------------------------------------------------
# STYLES
# ---------------------------------------------------------------------------
_ss = getSampleStyleSheet()

styles = {
    "CoverKicker": ParagraphStyle("CoverKicker", fontName="Helvetica-Bold", fontSize=11,
                                   textColor=ACCENT, leading=14, tracking=2, spaceAfter=10),
    "CoverTitle": ParagraphStyle("CoverTitle", fontName="Helvetica-Bold", fontSize=34,
                                  textColor=WHITE, leading=38, spaceAfter=8),
    "CoverSub": ParagraphStyle("CoverSub", fontName="Helvetica", fontSize=13,
                                textColor=colors.HexColor("#C9CACD"), leading=18),
    "H1": ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=20, textColor=CHARCOAL,
                          spaceBefore=4, spaceAfter=10, leading=24),
    "H2": ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=14, textColor=ACCENT,
                          spaceBefore=14, spaceAfter=8, leading=17),
    "H3": ParagraphStyle("H3", fontName="Helvetica-Bold", fontSize=11.5, textColor=CHARCOAL,
                          spaceBefore=10, spaceAfter=4, leading=14),
    "Body": ParagraphStyle("Body", fontName="Helvetica", fontSize=9.7, textColor=CHARCOAL,
                            leading=14, spaceAfter=6),
    "BodySmall": ParagraphStyle("BodySmall", fontName="Helvetica", fontSize=8.6, textColor=MUTED,
                                 leading=12.5, spaceAfter=4),
    "Cell": ParagraphStyle("Cell", fontName="Helvetica", fontSize=8.7, textColor=CHARCOAL, leading=11.5),
    "CellBold": ParagraphStyle("CellBold", fontName="Helvetica-Bold", fontSize=8.9, textColor=CHARCOAL, leading=11.5),
    "CellHead": ParagraphStyle("CellHead", fontName="Helvetica-Bold", fontSize=8.6, textColor=WHITE, leading=11),
    "TOCItem": ParagraphStyle("TOCItem", fontName="Helvetica", fontSize=11, textColor=CHARCOAL,
                               leading=22),
    "Disclaimer": ParagraphStyle("Disclaimer", fontName="Helvetica-Oblique", fontSize=8.8,
                                  textColor=MUTED, leading=13, spaceAfter=6),
    "Quote": ParagraphStyle("Quote", fontName="Helvetica-Oblique", fontSize=11, textColor=STEEL,
                             leading=16, spaceBefore=6, spaceAfter=6, leftIndent=10),
}

TABLE_HEAD_BG = CHARCOAL
TABLE_ALT_BG = colors.HexColor("#F1EFEA")
TABLE_GRID = colors.HexColor("#E3E0D8")


def std_table(data, col_widths, header=True, zebra=True, align_first_left=True):
    """A clean table: dark header row, thin grid, zebra striping."""
    t = Table(data, colWidths=col_widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.6, TABLE_GRID),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]
    if header:
        cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), TABLE_HEAD_BG),
        ]
    if zebra:
        start = 1 if header else 0
        for i in range(start, len(data)):
            if (i - start) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), TABLE_ALT_BG))
    t.setStyle(TableStyle(cmds))
    return t


def P(text, style="Body"):
    return Paragraph(text, styles[style])


def cell(text, bold=False, head=False):
    if head:
        return Paragraph(text, styles["CellHead"])
    return Paragraph(text, styles[styles and ("CellBold" if bold else "Cell")])


def section_rule():
    return HRFlowable(width="100%", thickness=1, color=LINE, spaceBefore=2, spaceAfter=12)


# ---------------------------------------------------------------------------
# PAGE TEMPLATES (cover / interior with running header+footer)
# ---------------------------------------------------------------------------
class BrandDoc(BaseDocTemplate):
    def __init__(self, filename, doc_title, **kw):
        self.doc_title = doc_title
        super().__init__(filename, pagesize=letter,
                          topMargin=0.9 * inch, bottomMargin=0.85 * inch,
                          leftMargin=0.8 * inch, rightMargin=0.8 * inch, **kw)
        w, h = letter
        cover_frame = Frame(0, 0, w, h, id="cover", leftPadding=0, rightPadding=0,
                             topPadding=0, bottomPadding=0)
        body_frame = Frame(self.leftMargin, self.bottomMargin,
                            w - self.leftMargin - self.rightMargin,
                            h - self.topMargin - self.bottomMargin, id="body")
        self.addPageTemplates([
            PageTemplate(id="Cover", frames=[cover_frame], onPage=self._draw_cover),
            PageTemplate(id="Body", frames=[body_frame], onPage=self._draw_body_page),
        ])

    def _draw_cover(self, canv, doc):
        w, h = letter
        canv.saveState()
        canv.setFillColor(INK)
        canv.rect(0, 0, w, h, fill=1, stroke=0)
        # accent corner bar
        canv.setFillColor(ACCENT)
        canv.rect(0, h - 0.16 * inch, w, 0.16 * inch, fill=1, stroke=0)
        # faint plate-stack motif: concentric rings bottom-right
        canv.setStrokeColor(colors.HexColor("#232427"))
        canv.setLineWidth(14)
        for r in (0.9, 1.35, 1.8):
            canv.circle(w - 0.4 * inch, 0.6 * inch, r * inch, stroke=1, fill=0)
        # wordmark
        canv.setFillColor(WHITE)
        canv.setFont("Helvetica-Bold", 13)
        canv.drawString(0.8 * inch, h - 0.75 * inch, BRAND_NAME)
        canv.setFillColor(ACCENT)
        canv.setFont("Helvetica-Bold", 13)
        canv.drawRightString(w - 0.8 * inch, h - 0.75 * inch, "")
        canv.restoreState()

    def _draw_body_page(self, canv, doc):
        w, h = letter
        canv.saveState()
        canv.setFillColor(PAPER)
        canv.rect(0, 0, w, h, fill=1, stroke=0)
        # header
        canv.setFillColor(CHARCOAL)
        canv.setFont("Helvetica-Bold", 8.5)
        canv.drawString(0.8 * inch, h - 0.62 * inch, BRAND_NAME)
        canv.setFillColor(MUTED)
        canv.setFont("Helvetica", 8.5)
        canv.drawRightString(w - 0.8 * inch, h - 0.62 * inch, self.doc_title)
        canv.setStrokeColor(LINE)
        canv.setLineWidth(0.7)
        canv.line(0.8 * inch, h - 0.72 * inch, w - 0.8 * inch, h - 0.72 * inch)
        # footer
        canv.setFillColor(MUTED)
        canv.setFont("Helvetica", 8)
        canv.drawString(0.8 * inch, 0.55 * inch, f"{WEBSITE}  ·  {SOCIAL}")
        canv.drawRightString(w - 0.8 * inch, 0.55 * inch, f"Page {doc.page - 1}")
        canv.restoreState()


def cover_flowables(kicker, title, subtitle, meta_lines):
    w, h = letter
    flows = [Spacer(1, 3.1 * inch)]
    flows.append(P(kicker.upper(), "CoverKicker"))
    flows.append(P(title, "CoverTitle"))
    flows.append(Spacer(1, 6))
    flows.append(P(subtitle, "CoverSub"))
    flows.append(Spacer(1, 22))
    meta_style = ParagraphStyle("meta", fontName="Helvetica", fontSize=9.5,
                                 textColor=colors.HexColor("#9A9CA1"), leading=15)
    flows.append(P("  &nbsp;/&nbsp;  ".join(meta_lines), "CoverSub"))
    return flows


def toc_flowables(entries):
    """entries: list of (label, ) -- page numbers omitted since flow length varies;
    instead we present it as a section index, which is honest and always correct."""
    flows = [P("Table of Contents", "H1"), section_rule()]
    items = []
    for i, label in enumerate(entries, 1):
        items.append(ListItem(P(f"{label}", "TOCItem"), leftIndent=6, value=f"{i:02d}"))
    flows.append(ListFlowable(items, bulletType="bullet", start=None, leftIndent=14,
                               bulletFontName="Helvetica-Bold", bulletColor=ACCENT))
    return flows


def disclaimer_block(extra=""):
    text = (
        "This guide is provided for general fitness and educational purposes only. It is not "
        "individualized medical, dietary, or professional training advice, and it is not a substitute "
        "for guidance from a physician, registered dietitian, or certified trainer who knows your health "
        "history. Consult a healthcare provider before beginning any new exercise or nutrition program, "
        "especially if you are pregnant, are new to exercise, or have an existing injury or medical "
        "condition. Stop any exercise that causes pain and seek qualified guidance. " + extra
    )
    return [P("A quick word before you start", "H2"), P(text, "Disclaimer"), section_rule()]
