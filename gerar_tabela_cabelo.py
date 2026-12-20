import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A4

# Palette
GREEN       = colors.HexColor("#93a889")
GREEN_DARK  = colors.HexColor("#6d8a64")
GREEN_LIGHT = colors.HexColor("#d4e0d0")
CREAM       = colors.HexColor("#faf8f5")
DARK        = colors.HexColor("#0d0d0d")
WHITE       = colors.white

# Fontes: Playfair para títulos, Helvetica-Bold para tabelas
FONTS_DIR = os.path.join(os.path.dirname(__file__), "fonts_pdf")
pf_path = os.path.join(FONTS_DIR, "PlayfairDisplay-Regular.ttf")
try:
    pdfmetrics.registerFont(TTFont("Playfair", pf_path))
    SERIF = "Playfair"
except:
    SERIF = "Times-Roman"

SANS      = "Helvetica"
SANS_BOLD = "Helvetica-Bold"

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Tabela_Cabelo.pdf")
c = canvas.Canvas(OUT, pagesize=A4)

# ── helpers ──────────────────────────────────────────────────────────────────
def draw_line(y, x0=2.5*cm, x1=W-2.5*cm, color=GREEN, width=0.5):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x0, y, x1, y)

def section_header(text, y):
    """Título de secção."""
    c.setFont(SERIF, 13)
    c.setFillColor(DARK)
    c.drawString(2.5*cm, y, text)
    draw_line(y - 0.35*cm, color=GREEN_LIGHT, width=0.5)

def make_table(data, y_top, col_widths):
    style = TableStyle([
        # Header
        ("BACKGROUND",    (0,0), (-1,0), GREEN),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), SANS_BOLD),
        ("FONTSIZE",      (0,0), (-1,0), 8),
        ("ALIGN",         (0,0), (-1,0), "CENTER"),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,0), 7),
        ("BOTTOMPADDING", (0,0), (-1,0), 7),
        # Body
        ("FONTNAME",      (0,1), (-1,-1), SANS_BOLD),
        ("FONTSIZE",      (0,1), (-1,-1), 9),
        ("TEXTCOLOR",     (0,1), (-1,-1), DARK),
        ("ALIGN",         (0,1), (0,-1), "LEFT"),
        ("ALIGN",         (1,1), (-1,-1), "CENTER"),
        ("TOPPADDING",    (0,1), (-1,-1), 6),
        ("BOTTOMPADDING", (0,1), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 12),
        ("RIGHTPADDING",  (0,0), (-1,-1), 12),
        # Alternating bg
        *[("BACKGROUND", (0,i), (-1,i), CREAM) for i in range(2, len(data), 2)],
        *[("BACKGROUND", (0,i), (-1,i), WHITE) for i in range(1, len(data), 2)],
        # Lines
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

# ════════════════════════════════════════════════════════════════════════════
# CABEÇALHO
c.setFillColor(CREAM)
c.rect(0, H-5*cm, W, 5*cm, fill=1, stroke=0)

c.setFont(SERIF, 36)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-2.6*cm, "PRIME")

c.setFont(SANS_BOLD, 7.5)
c.setFillColor(DARK)
spaced = "  ".join("ESTÉTICA & SALÃO")
c.drawCentredString(W/2, H-3.3*cm, spaced)

draw_line(H-3.9*cm, color=GREEN, width=1)

c.setFont(SANS_BOLD, 8)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-4.6*cm, "Tabela de Preços — Cabelo")

# ════════════════════════════════════════════════════════════════════════════
# DADOS — organizados em 3 colunas (Curto / Médio / Longo onde aplicável)

COL_W3 = [7*cm, 3.2*cm, 3.2*cm, 3.2*cm]   # 4 cols: serviço + 3 tamanhos
COL_W2 = [10*cm, 6.6*cm]                    # 2 cols: serviço + preço

y = H - 5.6*cm

# ── CORTE & STYLING ──────────────────────────────────────────────────────────
section_header("Corte & Styling", y)
y -= 0.9*cm

data_corte = [
    ["Serviço",                     "Curto", "Médio",  "Longo"],
    ["Corte com Brushing",          "32 €",  "35 €",   "38 €"],
    ["Só o Corte",                  "25 €",  "—",      "—"],
    ["Brushing",                    "15 €",  "18 €",   "24 €"],
    ["Brushing Intermediário",      "—",     "22 €",   "—"],
]
y = make_table(data_corte, y, COL_W3)

y -= 0.3*cm
# Franja separado por ser preço único
data_franja = [
    ["Serviço",   "Preço"],
    ["Franja",    "10 €"],
]
y = make_table(data_franja, y, COL_W2)

# ── COLORAÇÃO ────────────────────────────────────────────────────────────────
y -= 0.9*cm
section_header("Coloração & Tratamentos", y)
y -= 0.9*cm

data_cor = [
    ["Serviço",              "Curto",  "Médio",  "Longo"],
    ["Tinta",                "45 €",   "50 €",   "65 €"],
    ["Madeixas / Luzes",     "70 €",   "110 €",  "140 €"],
    ["Progressiva / Botox",  "70 €",   "90 €",   "a partir 130 €"],
]
y = make_table(data_cor, y, COL_W3)

# ── TRATAMENTOS & MAQUIAGEM ───────────────────────────────────────────────────
y -= 0.9*cm
section_header("Outros Serviços", y)
y -= 0.9*cm

data_outros = [
    ["Serviço",              "Preço"],
    ["Nutrição Capilar",     "35 €"],
    ["Maquiagem — Festa",    "50 €"],
    ["Maquiagem — Leve",     "38 €"],
]
y = make_table(data_outros, y, COL_W2)

# ── RODAPÉ ───────────────────────────────────────────────────────────────────
draw_line(2.8*cm, color=GREEN_LIGHT)
c.setFont(SANS_BOLD, 7.5)
c.setFillColor(DARK)
c.drawCentredString(W/2, 2.1*cm, "Os preços apresentados são por sessão, salvo indicação em contrário.")
c.drawCentredString(W/2, 1.4*cm, "PRIME Estética & Salão  ·  Porto")

c.save()
print(f"PDF gerado: {OUT}")
