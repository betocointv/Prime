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

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Tabela_Unhas.pdf")
c = canvas.Canvas(OUT, pagesize=A4)

def draw_line(y, x0=2.5*cm, x1=W-2.5*cm, color=GREEN, width=0.5):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x0, y, x1, y)

def section_header(text, y):
    c.setFont(SERIF, 11)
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

# ── CABEÇALHO ────────────────────────────────────────────────────────────────
c.setFillColor(CREAM)
c.rect(0, H-4*cm, W, 4*cm, fill=1, stroke=0)

c.setFont(SERIF, 30)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-1.9*cm, "PRIME")

c.setFont(SANS_BOLD, 7)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-2.55*cm, "  ".join("ESTÉTICA & SALÃO"))

draw_line(H-3.0*cm, color=GREEN, width=1)

c.setFont(SANS_BOLD, 8)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-3.6*cm, "Tabela de Preços — Unhas")

# ── CONTEÚDO ─────────────────────────────────────────────────────────────────
COL_2 = [10.6*cm, 6*cm]
COL_3 = [8*cm, 4*cm, 4.6*cm]

y = H - 4.4*cm

# MANICURE
section_header("Manicure", y)
y -= 0.6*cm

data_manicure = [
    ["Serviço",               "Preço"],
    ["Simples — Mão",         "10 €"],
    ["Simples — Pé",          "15 €"],
    ["Pedicure Completo c/ Verniz Normal", "25 €"],
]
y = make_table(data_manicure, y, COL_2)

# GELINHO
y -= 0.6*cm
section_header("Manicure de Gelinho", y)
y -= 0.6*cm

data_gel = [
    ["Serviço",               "Preço"],
    ["Mão",                   "15 €"],
    ["Mão com Reforço",       "20 €"],
    ["Pé",                    "20 €"],
]
y = make_table(data_gel, y, COL_2)

# EXTENSÃO GEL
y -= 0.6*cm
section_header("Extensão em Gel", y)
y -= 0.6*cm

data_ext_gel = [
    ["Serviço",                        "Tamanho",          "Preço"],
    ["Extensão em Gel — Mão",          "Pequena / Média",  "30 €"],
    ["Extensão em Gel — Mão",          "L / XXL",          "35 €"],
    ["Manutenção em Gel (até 30 dias)","—",                "27 €"],
    ["Manutenção em Gel (após 30 dias)","—",               "30 €"],
]
y = make_table(data_ext_gel, y, COL_3)

# ACRÍLICO
y -= 0.6*cm
section_header("Extensão de Acrílico", y)
y -= 0.6*cm

data_acrilico = [
    ["Serviço",                    "Tamanho",         "Preço"],
    ["Extensão de Acrílico",       "Pequena / Média", "35 €"],
    ["Extensão de Acrílico",       "L / XXL",         "40 €"],
    ["Manutenção de Acrílico",     "—",               "30 €"],
]
y = make_table(data_acrilico, y, COL_3)

# NAIL ART
y -= 0.6*cm
section_header("Nail Art", y)
y -= 0.6*cm

data_art = [
    ["Serviço",                        "Preço"],
    ["Nail Art — Francesinha / Película", "5 €"],
]
y = make_table(data_art, y, COL_2)

# ── RODAPÉ ───────────────────────────────────────────────────────────────────
draw_line(2.8*cm, color=GREEN_LIGHT)
c.setFont(SANS_BOLD, 7.5)
c.setFillColor(DARK)
c.drawCentredString(W/2, 2.1*cm, "Os preços apresentados são por sessão, salvo indicação em contrário.")
c.drawCentredString(W/2, 1.4*cm, "PRIME Estética & Salão  ·  Porto")

c.save()
print(f"PDF gerado: {OUT}")
