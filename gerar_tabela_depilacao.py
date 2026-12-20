import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A4

GREEN       = colors.HexColor("#93a889")
GREEN_DARK  = colors.HexColor("#6d8a64")
GREEN_LIGHT = colors.HexColor("#d4e0d0")
CREAM       = colors.HexColor("#faf8f5")
DARK        = colors.HexColor("#0d0d0d")
WHITE       = colors.white

FONTS_DIR = os.path.join(os.path.dirname(__file__), "fonts_pdf")
pf_path = os.path.join(FONTS_DIR, "PlayfairDisplay-Regular.ttf")
try:
    pdfmetrics.registerFont(TTFont("Playfair", pf_path))
    SERIF = "Playfair"
except:
    SERIF = "Times-Roman"

SANS      = "Helvetica"
SANS_BOLD = "Helvetica-Bold"

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Tabela_Depilacao.pdf")
c = canvas.Canvas(OUT, pagesize=A4)

# ── helpers ───────────────────────────────────────────────────────────────────
def draw_line(y, x0=2.5*cm, x1=W-2.5*cm, color=GREEN, width=0.5):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x0, y, x1, y)

def section_header(text, y, tag_text=None):
    if tag_text:
        c.setFont(SANS_BOLD, 7)
        c.setFillColor(GREEN_DARK)
        c.drawString(2.5*cm, y + 0.45*cm, tag_text.upper())
    c.setFont(SERIF, 12)
    c.setFillColor(DARK)
    c.drawString(2.5*cm, y, text)
    draw_line(y - 0.3*cm, color=GREEN_LIGHT, width=0.5)

def make_table(data, y_top, col_widths):
    style = TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), GREEN),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), SANS_BOLD),
        ("FONTSIZE",      (0,0), (-1,0), 8),
        ("ALIGN",         (0,0), (-1,0), "CENTER"),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,0), 5),
        ("BOTTOMPADDING", (0,0), (-1,0), 5),
        ("FONTNAME",      (0,1), (-1,-1), SANS_BOLD),
        ("FONTSIZE",      (0,1), (-1,-1), 9),
        ("TEXTCOLOR",     (0,1), (-1,-1), DARK),
        ("ALIGN",         (0,1), (0,-1), "LEFT"),
        ("ALIGN",         (1,1), (-1,-1), "CENTER"),
        ("TOPPADDING",    (0,1), (-1,-1), 4),
        ("BOTTOMPADDING", (0,1), (-1,-1), 4),
        ("LEFTPADDING",   (0,0), (-1,-1), 12),
        ("RIGHTPADDING",  (0,0), (-1,-1), 12),
        *[("BACKGROUND", (0,i), (-1,i), CREAM) for i in range(2, len(data), 2)],
        *[("BACKGROUND", (0,i), (-1,i), WHITE) for i in range(1, len(data), 2)],
        ("LINEBELOW", (0,0), (-1,0), 0, GREEN_DARK),
        ("LINEBELOW", (0,1), (-1,-1), 0.3, GREEN_LIGHT),
        ("BOX",       (0,0), (-1,-1), 0.5, GREEN),
    ])
    t = Table(data, colWidths=col_widths)
    t.setStyle(style)
    t_w, t_h = t.wrapOn(c, W - 5*cm, H)
    x = (W - t_w) / 2
    y = y_top - t_h
    t.drawOn(c, x, y)
    return y

def draw_header(title_line):
    c.setFillColor(CREAM)
    c.rect(0, H - 4*cm, W, 4*cm, fill=1, stroke=0)
    c.setFont(SERIF, 30)
    c.setFillColor(DARK)
    c.drawCentredString(W/2, H - 1.9*cm, "PRIME")
    c.setFont(SANS_BOLD, 7)
    c.setFillColor(DARK)
    c.drawCentredString(W/2, H - 2.55*cm, "  ".join("ESTÉTICA & SALÃO"))
    draw_line(H - 3.05*cm, color=GREEN, width=1)
    c.setFont(SANS_BOLD, 8)
    c.setFillColor(DARK)
    c.drawCentredString(W/2, H - 3.65*cm, title_line)

def draw_footer():
    draw_line(2.6*cm, color=GREEN_LIGHT)
    c.setFont(SANS_BOLD, 7.5)
    c.setFillColor(DARK)
    c.drawCentredString(W/2, 1.9*cm, "Os preços apresentados são por sessão, salvo indicação em contrário.")
    c.drawCentredString(W/2, 1.2*cm, "PRIME Estética & Salão  ·  Porto")

# ════════════════════════════════════════════════════════════════════════════
# PÁGINA 1 — DEPILAÇÃO DE CERA
# ════════════════════════════════════════════════════════════════════════════
draw_header("Tabela de Preços — Depilação de Cera")

COL_2M = [11*cm, 5.6*cm]   # Mulher 2 cols
COL_2H = [11*cm, 5.6*cm]   # Homem 2 cols

y = H - 4.55*cm

# ── CERA — MULHER ─────────────────────────────────────────────────────────────
section_header("Depilação de Cera — Mulher", y, tag_text="Cera · Mulher")
y -= 0.75*cm

data_cera_m = [
    ["Área",               "Preço"],
    ["Buço",               "3 €"],
    ["Rosto",              "20 €"],
    ["Axila",              "8 €"],
    ["Nariz",              "3 €"],
    ["Sobrancelha",        "7 €"],
    ["Virilha Biquíni",    "8 €"],
    ["Virilha Completo",   "12 €"],
    ["Braço",              "12 €"],
    ["Barriga",            "20 €"],
    ["Meia Perna",         "10 €"],
    ["Perna Completa",     "15 €"],
]
y = make_table(data_cera_m, y, COL_2M)

# ── CERA — HOMEM ──────────────────────────────────────────────────────────────
y -= 1.2*cm
section_header("Depilação de Cera — Homem", y, tag_text="Cera · Homem")
y -= 0.75*cm

data_cera_h = [
    ["Área",               "Preço"],
    ["Axila",              "12 €"],
    ["Nariz",              "3 €"],
    ["Braço",              "15 €"],
    ["Peito",              "15 €"],
    ["Barriga / Camisão",  "15 €"],
    ["Costas",             "15 €"],
    ["Meia Perna",         "15 €"],
    ["Perna Completa",     "20 €"],
]
y = make_table(data_cera_h, y, COL_2H)

draw_footer()

# ════════════════════════════════════════════════════════════════════════════
# PÁGINA 2 — DEPILAÇÃO A LASER
# ════════════════════════════════════════════════════════════════════════════
c.showPage()
draw_header("Tabela de Preços — Depilação a Laser")

y = H - 4.55*cm

section_header("Depilação a Laser — Preços por Área", y, tag_text="Laser · Por Sessão")
y -= 0.75*cm

data_laser = [
    ["Área",                        "Preço"],
    ["Rosto",                       "20 €"],
    ["Axilas",                      "15 €"],
    ["Virilha Simples",             "20 €"],
    ["Virilha Completa",            "30 €"],
    ["Barriga",                     "20 €"],
    ["Costas",                      "30 €"],
    ["Nádegas",                     "20 €"],
    ["Meia Perna",                  "25 €"],
    ["Perna Inteira",               "40 €"],
    ["Corpo Inteiro — Mulher",      "59,90 €"],
    ["Corpo Inteiro — Homem",       "69,90 €"],
]
y = make_table(data_laser, y, [11*cm, 5.6*cm])

draw_footer()

c.save()
print(f"PDF gerado: {OUT}")
