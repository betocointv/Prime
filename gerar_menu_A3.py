import os
from reportlab.lib.pagesizes import A3
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A3   # portrait: 841.89 x 1190.55 pt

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

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Menu_A3.pdf")
c = canvas.Canvas(OUT, pagesize=A3)

# ── Layout ────────────────────────────────────────────────────────────────────
MARGIN   = 1.2*cm
GAP      = 0.8*cm
COL_W    = (W - 2*MARGIN - GAP) / 2
LEFT_X   = MARGIN
RIGHT_X  = MARGIN + COL_W + GAP

HEADER_H = 3.8*cm
FOOTER_H = 2.5*cm
START_Y  = H - HEADER_H - 0.4*cm

GAP_SEC  = 0.85*cm
GAP_TBL  = 0.5*cm

# ── Helpers ───────────────────────────────────────────────────────────────────
def hline(y, x0=None, x1=None, color=GREEN, width=0.5):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x0 or MARGIN, y, x1 or W - MARGIN, y)

def sec(text, x, y):
    """Section title + underline. Returns y below underline."""
    c.setFont(SERIF, 10.5)
    c.setFillColor(DARK)
    c.drawString(x, y, text)
    c.setStrokeColor(GREEN_LIGHT)
    c.setLineWidth(0.5)
    c.line(x, y - 0.28*cm, x + COL_W, y - 0.28*cm)
    return y - 0.65*cm

def tbl(data, y_top, x_off, col_widths, font_size=8.5):
    # sempre preenche exatamente COL_W, independente dos pesos
    total = sum(col_widths)
    col_widths = [COL_W * w / total for w in col_widths]
    style = TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), GREEN),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), SANS_BOLD),
        ("FONTSIZE",      (0,0), (-1,0), 7.5),
        ("ALIGN",         (0,0), (-1,0), "CENTER"),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,0), 4),
        ("BOTTOMPADDING", (0,0), (-1,0), 4),
        ("FONTNAME",      (0,1), (-1,-1), SANS_BOLD),
        ("FONTSIZE",      (0,1), (-1,-1), font_size),
        ("TEXTCOLOR",     (0,1), (-1,-1), DARK),
        ("ALIGN",         (0,1), (0,-1), "LEFT"),
        ("ALIGN",         (1,1), (-1,-1), "CENTER"),
        ("TOPPADDING",    (0,1), (-1,-1), 3.5),
        ("BOTTOMPADDING", (0,1), (-1,-1), 3.5),
        ("LEFTPADDING",   (0,0), (-1,-1), 9),
        ("RIGHTPADDING",  (0,0), (-1,-1), 9),
        *[("BACKGROUND", (0,i), (-1,i), CREAM) for i in range(2, len(data), 2)],
        *[("BACKGROUND", (0,i), (-1,i), WHITE) for i in range(1,  len(data), 2)],
        ("LINEBELOW", (0,0), (-1,0), 0,    GREEN_DARK),
        ("LINEBELOW", (0,1), (-1,-1), 0.3, GREEN_LIGHT),
        ("BOX",       (0,0), (-1,-1), 0.5, GREEN),
    ])
    t = Table(data, colWidths=col_widths)
    t.setStyle(style)
    _, t_h = t.wrapOn(c, COL_W, H)
    t.drawOn(c, x_off, y_top - t_h)
    return y_top - t_h

def C2(a, b):       return [a*cm, b*cm]
def C3(a, b, c):    return [a*cm, b*cm, c*cm]
def C4(a, b, c, d): return [a*cm, b*cm, c*cm, d*cm]

# ════════════════════════════════════════════════════════════════════════════
# CABEÇALHO
# ════════════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, H - HEADER_H, W, HEADER_H, fill=1, stroke=0)

c.setFont(SERIF, 44)
c.setFillColor(DARK)
c.drawCentredString(W/2, H - 2.0*cm, "PRIME")

c.setFont(SANS_BOLD, 9)
c.setFillColor(DARK)
c.drawCentredString(W/2, H - 2.85*cm, "  ".join("ESTÉTICA & SALÃO"))

hline(H - 3.45*cm, color=GREEN, width=1.2)

# divisor vertical entre colunas
c.setStrokeColor(GREEN_LIGHT)
c.setLineWidth(0.6)
c.line(W/2, H - HEADER_H - 0.2*cm, W/2, FOOTER_H + 0.3*cm)

# ════════════════════════════════════════════════════════════════════════════
# COLUNA ESQUERDA
# ════════════════════════════════════════════════════════════════════════════
y = START_Y

# ── 1. MASSAGENS ─────────────────────────────────────────────────────────────
y = sec("Massagens & Tratamentos Corporais", LEFT_X, y)
y = tbl([
    ["Tratamento",              "Preço"],
    ["Massagem Terapêutica",    "50 €"],
    ["Massagem Modeladora",     "55 €"],
    ["Massagem Relaxante",      "55 €"],
    ["Drenagem Linfática",      "50 €"],
], y, LEFT_X, C2(9.2, 4.0))

# ── 2. CANETA / LIPO ─────────────────────────────────────────────────────────
y -= GAP_SEC
y = sec("Caneta Pressurizada / Lipo sem Corte", LEFT_X, y)
y = tbl([
    ["Tratamento",            "Preço / Pacote"],
    ["Abdômen",               "250 € (5 sessões)"],
    ["Lipo de Papada",        "150 € (3 sessões)"],
    ["Skinbooster",           "150 €"],
    ["Limpeza de Pele",       "50 €"],
    ["Microagulhamento",      "50 € — pacote a combinar"],
    ["Rádio Frequência",      "45 € — pacote a combinar"],
    ["Jato de Plasma",        "35 € (1 área)"],
], y, LEFT_X, C2(7.5, 5.7))

# ── 3. DEPILAÇÃO CERA MULHER ─────────────────────────────────────────────────
y -= GAP_SEC
y = sec("Depilação de Cera — Mulher", LEFT_X, y)
y = tbl([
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
], y, LEFT_X, C2(9.2, 4.0))

# ── 5. DEPILAÇÃO CERA HOMEM ──────────────────────────────────────────────────
y -= GAP_SEC
y = sec("Depilação de Cera — Homem", LEFT_X, y)
y = tbl([
    ["Área",               "Preço"],
    ["Axila",              "12 €"],
    ["Nariz",              "3 €"],
    ["Braço",              "15 €"],
    ["Peito",              "15 €"],
    ["Barriga / Camisão",  "15 €"],
    ["Costas",             "15 €"],
    ["Meia Perna",         "15 €"],
    ["Perna Completa",     "20 €"],
], y, LEFT_X, C2(9.2, 4.0))

# ── 6. LASER — parte 1 (coluna esquerda) ─────────────────────────────────────
y -= GAP_SEC
y = sec("Depilação a Laser — Por Área", LEFT_X, y)
y = tbl([
    ["Área",                   "Preço"],
    ["Rosto",                  "20 €"],
    ["Axilas",                 "15 €"],
    ["Virilha Simples",        "20 €"],
    ["Virilha Completa",       "30 €"],
    ["Barriga",                "20 €"],
    ["Costas",                 "30 €"],
], y, LEFT_X, C2(9.2, 4.0))

# nota de rodapé inline — coluna esquerda, abaixo da tabela laser
y -= 0.5*cm
c.setFont(SANS_BOLD, 7)
c.setFillColor(DARK)
c.drawString(LEFT_X, y, "* Os preços apresentados são por sessão, salvo indicação em contrário.  ·  PRIME Estética & Salão  ·  Porto")

# ════════════════════════════════════════════════════════════════════════════
# COLUNA DIREITA
# ════════════════════════════════════════════════════════════════════════════
y = START_Y

# ── 6. CABELO — CORTE & STYLING (com Franja incluída) ────────────────────────
y = sec("Corte & Styling", RIGHT_X, y)
y = tbl([
    ["Serviço",                 "Curto", "Médio", "Longo"],
    ["Corte com Brushing",      "32 €",  "35 €",  "38 €"],
    ["Só o Corte",              "25 €",  "—",     "—"],
    ["Franja",                  "10 €",  "—",     "—"],
    ["Brushing",                "15 €",  "18 €",  "24 €"],
    ["Brushing Intermediário",  "—",     "22 €",  "—"],
], y, RIGHT_X, C4(6.0, 2.4, 2.4, 2.4), font_size=8)

# ── 7. COLORAÇÃO ─────────────────────────────────────────────────────────────
y -= GAP_SEC
y = sec("Coloração & Tratamentos", RIGHT_X, y)
y = tbl([
    ["Serviço",              "Curto",  "Médio",  "Longo"],
    ["Tinta",                "45 €",   "50 €",   "65 €"],
    ["Madeixas / Luzes",     "70 €",   "110 €",  "140 €"],
    ["Progressiva / Botox",  "70 €",   "90 €",   "a partir 130 €"],
    ["Nutrição Capilar",     "35 €",   "—",      "—"],
], y, RIGHT_X, C4(6.0, 2.4, 2.4, 2.4), font_size=8)

y -= GAP_TBL
y = sec("Maquiagem", RIGHT_X, y)
y = tbl([
    ["Serviço",           "Preço"],
    ["Festa",             "50 €"],
    ["Leve",              "38 €"],
], y, RIGHT_X, C2(9.2, 4.0))

# ── SOBRANCELHAS (coluna direita) ─────────────────────────────────────────────
y -= GAP_SEC
y = sec("Sobrancelhas", RIGHT_X, y)
y = tbl([
    ["Serviço",                                 "Preço"],
    ["Design de Sobrancelhas",                  "10 €"],
    ["Design com Henna",                        "15 €"],
    ["Brow Lamination",                         "25 €"],
    ["Brow Lamination c/ Tintura ou Henna",     "30 €"],
], y, RIGHT_X, C2(9.2, 4.0))

# ── 8. UNHAS ─────────────────────────────────────────────────────────────────
y -= GAP_SEC
y = sec("Manicure & Unhas", RIGHT_X, y)
y = tbl([
    ["Serviço",                           "Preço"],
    ["Manicure Simples — Mão",            "10 €"],
    ["Manicure Simples — Pé",             "15 €"],
    ["Pedicure Completo c/ Verniz",       "25 €"],
    ["Manicure Gelinho — Mão",            "15 €"],
    ["Manicure Gelinho c/ Reforço",       "20 €"],
    ["Manicure Gelinho — Pé",             "20 €"],
], y, RIGHT_X, C2(9.2, 4.0))

y -= GAP_TBL
y = sec("Extensões & Nail Art", RIGHT_X, y)
y = tbl([
    ["Serviço",                         "Tamanho",          "Preço"],
    ["Extensão em Gel",                 "Pequena / Média",  "30 €"],
    ["Extensão em Gel",                 "L / XXL",          "35 €"],
    ["Manutenção Gel (até 30 dias)",    "—",                "27 €"],
    ["Manutenção Gel (após 30 dias)",   "—",                "30 €"],
    ["Extensão Acrílico",               "Pequena / Média",  "35 €"],
    ["Extensão Acrílico",               "L / XXL",          "40 €"],
    ["Manutenção Acrílico",             "—",                "30 €"],
    ["Nail Art — Francesinha/Película", "—",                "5 €"],
], y, RIGHT_X, C3(7.1, 4.0, 2.15), font_size=8)

# ── 9. LASER — parte 2 (coluna direita, continuação) ─────────────────────────
y -= GAP_SEC
y = sec("Depilação a Laser — continuação", RIGHT_X, y)
y = tbl([
    ["Área",                       "Preço"],
    ["Nádegas",                    "20 €"],
    ["Meia Perna",                 "25 €"],
    ["Perna Inteira",              "40 €"],
    ["Corpo Inteiro — Mulher",     "59,90 €"],
    ["Corpo Inteiro — Homem",      "69,90 €"],
], y, RIGHT_X, C2(9.2, 4.0))

# ════════════════════════════════════════════════════════════════════════════
# RODAPÉ
# ════════════════════════════════════════════════════════════════════════════
hline(FOOTER_H - 0.2*cm, color=GREEN_LIGHT)
c.setFont(SANS_BOLD, 8)
c.setFillColor(DARK)
c.drawString(LEFT_X, FOOTER_H - 0.95*cm, "PRIME Estética & Salão  ·  Porto")

c.save()
print(f"PDF gerado: {OUT}")
