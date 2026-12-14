"""Render an AgroCheck credit report PDF from a JSON file.

Usage:
    python make_credit_report.py demo-report.json ../examples/DEMO_credit-report.pdf

Requires: reportlab (pip install reportlab). The layout copies the one-page
AgroCheck credit report (see ../examples/DEMO_credit-report.pdf).
"""

import json
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ASSETS = Path(__file__).parent / "assets"
W, H = 595, 842  # A4 in points
LEFT, RIGHT = 10, 586

INK = HexColor("#333333")
MUTED = HexColor("#6B7280")
LABEL = HexColor("#555555")
RULE = HexColor("#E5E7EB")
PANEL = HexColor("#F3F4F6")
NOTE_BG = HexColor("#FEF3D7")
NOTE_ICON = HexColor("#F5C044")
PILL = {
    "bad": (HexColor("#FBD5D5"), HexColor("#3B1A1A")),
    "good": (HexColor("#D1FAE5"), HexColor("#064E3B")),
    "grey": (HexColor("#EEEEEE"), HexColor("#6B7280")),
}

DISCLAIMER = (
    "Disclaimer: The information in this message is private and confidential, and only intended for the "
    "addressee. Should you receive this message by mistake, we kindly ask you to contact us immediately and "
    "destroy the message. AgroCheck cannot guarantee the correctness, completeness and timeliness of this "
    "information. No rights can therefore be derived from this information. AgroCheck excludes all liability "
    "for any damage, direct or indirect and of any nature whatsoever, arising from or in any way related to "
    "the use of this information. Any use of the contents, reproduction or disclosure to third parties is "
    "strictly prohibited without written permission of AgroCheck."
)

LEFT_FIELDS = ["Company name", "Address", "Postcode", "City", "Address 2",
               "Country", "Telephone", "Telephone 2", "Mobile", "Offices"]
RIGHT_FIELDS = ["Social Media", "Website", "Email", "VAT number", "Registration number",
                "Date established", "Director", "Director 2", "Holding", "Employees"]
LINK_FIELDS = {"Social Media", "Website", "Email"}
FIGURE_COLS = [("Year", 10, 75), ("Revenue", 87, 188), ("Profit", 200, 275),
               ("Net worth", 288, 401), ("Working capital", 414, 574)]


def register_fonts():
    try:
        pdfmetrics.registerFont(TTFont("Lato", str(ASSETS / "Lato-Regular.ttf")))
        pdfmetrics.registerFont(TTFont("Lato-Bold", str(ASSETS / "Lato-Bold.ttf")))
        return "Lato", "Lato-Bold"
    except Exception:
        return "Helvetica", "Helvetica-Bold"


def top(y):
    """Convert a distance from the top of the page into reportlab's bottom-up y."""
    return H - y


def pill(c, x, y_base, text, kind, font, size=7, pad_x=6, height=12, align="left"):
    bg, fg = PILL[kind]
    w = pdfmetrics.stringWidth(text, font, size) + 2 * pad_x
    if align == "right":
        x -= w
    c.setFillColor(bg)
    c.roundRect(x, y_base - 3, w, height, height / 2, stroke=0, fill=1)
    c.setFillColor(fg)
    c.setFont(font, size)
    c.drawString(x + pad_x, y_base, text)
    return w


def paragraph(c, text, font, size, x, y_top, width, color=INK, leading=None):
    style = ParagraphStyle("p", fontName=font, fontSize=size, leading=leading or size * 1.35, textColor=color)
    p = Paragraph(text, style)
    _, h = p.wrap(width, 1000)
    p.drawOn(c, x, top(y_top) - h)
    return h


def build(data, out_path):
    reg, bold = register_fonts()
    c = canvas.Canvas(str(out_path), pagesize=(W, H))
    c.setTitle(f"Credit report - {data['company']['Company name']}")
    c.setAuthor("AgroCheck")

    # Header band (logo, website, email)
    c.drawImage(ImageReader(str(ASSETS / "header.png")), 0, top(67), width=W, height=67)

    # Title and date
    c.setFillColor(INK)
    c.setFont(bold, 23)
    c.drawString(LEFT, top(102), "Credit report")
    c.setFont(reg, 9)
    date_w = c.stringWidth(data["date"], reg, 9)
    c.drawRightString(RIGHT, top(98), data["date"])
    pill(c, RIGHT - date_w - 6, top(98), "date:", "grey", reg, size=6, pad_x=4, height=11, align="right")
    label = "DEMO – FICTIONAL DATA" if data.get("demo") else data.get("label")
    if label:
        pill(c, LEFT + c.stringWidth("Credit report", bold, 23) + 10, top(98), label, "bad", bold, size=7)

    # Customer / report costs / credit limit panels
    c.setFillColor(PANEL)
    c.roundRect(LEFT, top(192), 334, 72, 5, stroke=0, fill=1)
    c.roundRect(362, top(192), RIGHT - 362, 72, 5, stroke=0, fill=1)
    for x, label, value in [(26, "Customer:", data["customer"]), (158, "Report costs:", data["report_costs"])]:
        c.setFillColor(INK)
        c.setFont(bold, 11)
        c.drawString(x, top(151), label)
        c.setFillColor(MUTED)
        c.setFont(reg, 8.5)
        c.drawString(x, top(169), value)
    c.setFillColor(INK)
    c.setFont(bold, 11)
    c.drawString(379, top(151), "Credit limit:")
    limit = data["credit_limit"]
    pill(c, 379, top(170), "YES" if limit["approved"] else "NO",
         "good" if limit["approved"] else "bad", bold, size=7, pad_x=7, height=14)
    c.setFillColor(INK)
    c.setFont(reg, 12)
    c.drawRightString(569, top(172), limit["amount"])

    # Company details
    c.setFont(bold, 15)
    c.drawString(LEFT, top(226), "Company details")
    cols = [(LEFT_FIELDS, 10, 91, 97, 286), (RIGHT_FIELDS, 303, 384, 395, RIGHT)]
    for fields, lx, lx_end, vx, vx_end in cols:
        for i, name in enumerate(fields):
            y = 250 + i * 21
            c.setFillColor(LABEL)
            c.setFont(reg, 6.5)
            c.drawString(lx, top(y), name)
            raw = data["company"].get(name, "-")
            status = None
            if isinstance(raw, dict):
                raw, status = raw["value"], raw.get("status")
            c.setFillColor(INK)
            c.setFont(reg, 8.5)
            c.drawString(vx, top(y + 2), raw)
            vw = c.stringWidth(raw, reg, 8.5)
            if name in LINK_FIELDS and raw != "-":
                c.setStrokeColor(INK)
                c.setLineWidth(0.5)
                c.line(vx, top(y + 3.5), vx + vw, top(y + 3.5))
            if status:
                pill(c, vx + vw + 6, top(y + 2), status, "good" if status == "VALID" else "bad", bold, size=5.5, pad_x=5, height=10)
            c.setStrokeColor(RULE)
            c.setLineWidth(0.8)
            c.line(lx, top(y + 7), lx_end, top(y + 7))
            c.line(vx - 3, top(y + 7), vx_end, top(y + 7))

    # Annual figures
    c.setFillColor(INK)
    c.setFont(bold, 15)
    c.drawString(LEFT, top(472), "Annual figures")
    rows = data.get("annual_figures", [])
    for name, x0, x1 in FIGURE_COLS:
        c.setFillColor(PANEL)
        c.rect(x0, top(502), x1 - x0, 19, stroke=0, fill=1)
        c.setFillColor(MUTED)
        c.setFont(reg, 8.5)
        c.drawString(x0 + 10, top(495), name)
        for r, row in enumerate(rows):
            c.setFillColor(INK)
            c.drawString(x0 + 10, top(515 + r * 15), row.get(name, "-"))
    y = 511 + len(rows) * 15 + (6 if rows else 0)

    # Notification (yellow box, height follows the text)
    text_w = RIGHT - LEFT - 20
    style = ParagraphStyle("n", fontName=reg, fontSize=8, leading=11.5, textColor=INK)
    note = Paragraph(data["notification"], style)
    _, nh = note.wrap(text_w, 1000)
    box_h = nh + 30
    c.setFillColor(NOTE_BG)
    c.roundRect(LEFT, top(y + box_h), RIGHT - LEFT, box_h, 6, stroke=0, fill=1)
    c.setFillColor(NOTE_ICON)
    c.circle(LEFT + 15, top(y + 14), 4.5, stroke=0, fill=1)
    c.setFillColor(INK)
    c.setFont(bold, 7)
    c.drawCentredString(LEFT + 15, top(y + 16.5), "!")
    c.setFont(reg, 8.5)
    c.drawString(LEFT + 25, top(y + 17), "Notification")
    note.drawOn(c, LEFT + 10, top(y + 24) - nh)
    y += box_h + 9

    # Advice (white box with border)
    ah_style = ParagraphStyle("a", fontName=reg, fontSize=8.5, leading=11.5, textColor=INK)
    adv = Paragraph(data["advice"], ah_style)
    _, ah = adv.wrap(text_w, 1000)
    box_h = max(73, ah + 34)
    c.setStrokeColor(RULE)
    c.setLineWidth(1)
    c.setFillColorRGB(1, 1, 1)
    c.roundRect(LEFT, top(y + box_h), RIGHT - LEFT, box_h, 6, stroke=1, fill=1)
    c.setStrokeColor(INK)
    c.setLineWidth(0.7)
    c.circle(LEFT + 15, top(y + 14), 4.2, stroke=1, fill=0)
    c.setFillColor(INK)
    c.setFont(bold, 6)
    c.drawCentredString(LEFT + 15, top(y + 16.2), "i")
    c.setFont(reg, 8.5)
    c.drawString(LEFT + 25, top(y + 17), "Advice")
    adv.drawOn(c, LEFT + 10, top(y + 22) - ah)
    y += box_h + 12

    # Disclaimer band
    d_style = ParagraphStyle("d", fontName=reg, fontSize=5.8, leading=8.5, textColor=MUTED)
    disc = Paragraph(DISCLAIMER, d_style)
    _, dh = disc.wrap(475, 200)
    band_h = dh + 24
    c.setFillColor(PANEL)
    c.rect(0, top(y + band_h), W, band_h, stroke=0, fill=1)
    disc.drawOn(c, 57, top(y + 12) - dh)

    c.showPage()
    c.save()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        build(json.load(f), sys.argv[2])
    print(f"Wrote {sys.argv[2]}")
