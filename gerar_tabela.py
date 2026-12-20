import urllib.request
import os
import sys

# Download fonts from Google Fonts
FONTS_DIR = os.path.join(os.path.dirname(__file__), "fonts_pdf")
os.makedirs(FONTS_DIR, exist_ok=True)

fonts = {
    "PlayfairDisplay-Regular": "https://fonts.gstatic.com/s/playfairdisplay/v37/nuFvD-vYSZviVYUb_rj3ij__anPXJzDwcbmjWBN2PKd3vXDXbtXK-F2qC0s.woff2",
    "PlayfairDisplay-Bold":    "https://fonts.gstatic.com/s/playfairdisplay/v37/nuFvD-vYSZviVYUb_rj3ij__anPXJzDwcbmjWBN2PKd3vXDXbtM4-F2qC0s.woff2",
    "Montserrat-Regular":      "https://fonts.gstatic.com/s/montserrat/v29/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtr6Hw5aXx-p7K4KLg.woff2",
    "Montserrat-SemiBold":     "https://fonts.gstatic.com/s/montserrat/v29/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtZ6Hw5aXx-p7K4KLg.woff2",
}

# Use TTF instead — download from GitHub mirror
ttf_fonts = {
    "PlayfairDisplay-Regular": "https://github.com/google/fonts/raw/main/ofl/playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf",
    "Montserrat-Regular":      "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf",
}

print("A verificar fontes...")
for name, url in ttf_fonts.items():
    path = os.path.join(FONTS_DIR, f"{name}.ttf")
    if not os.path.exists(path):
        print(f"  A descarregar {name}...")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r, open(path, "wb") as f:
                f.write(r.read())
            print(f"  OK: {name}")
        except Exception as e:
            print(f"  ERRO {name}: {e}")
    else:
        print(f"  OK (cache): {name}")

# ── PDF ─────────────────────────────────────────────────────────────────────
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A4  # 595 x 842 pt

# Palette do site
GREEN       = colors.HexColor("#93a889")
GREEN_DARK  = colors.HexColor("#6d8a64")
GREEN_LIGHT = colors.HexColor("#d4e0d0")
CREAM       = colors.HexColor("#faf8f5")
DARK        = colors.HexColor("#0d0d0d")
MUTED       = colors.HexColor("#6b6b6b")
WHITE       = colors.white

# Register fonts (variable TTF — register as static weight)
pf_path  = os.path.join(FONTS_DIR, "PlayfairDisplay-Regular.ttf")
ms_path  = os.path.join(FONTS_DIR, "Montserrat-Regular.ttf")

try:
    pdfmetrics.registerFont(TTFont("Playfair", pf_path))
    pdfmetrics.registerFont(TTFont("Montserrat", ms_path))
    SERIF = "Playfair"
    SANS  = "Montserrat"
    print("Fontes registadas.")
except Exception as e:
    print(f"Fontes custom falhou ({e}), usando Helvetica/Times.")
    SERIF = "Times-Roman"
    SANS  = "Helvetica"

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Tabela_Precos.pdf")
c = canvas.Canvas(OUT, pagesize=A4)

# ── helpers ──────────────────────────────────────────────────────────────────
def draw_line(y, x0=3*cm, x1=W-3*cm, color=GREEN, width=0.5):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x0, y, x1, y)

def tag(text, y):
    c.setFont(SANS, 8)
    c.setFillColor(DARK)
    spaced = "  ".join(text.upper())
    c.drawCentredString(W/2, y, spaced)

def section_title(text, y):
    c.setFont(SERIF, 18)
    c.setFillColor(DARK)
    c.drawCentredString(W/2, y, text)

def make_table(data, y_top, col_widths, row_h=28):
    """Draw table starting at y_top, returns bottom y."""
    style = TableStyle([
        # Header row
        ("BACKGROUND",   (0,0), (-1,0), GREEN),
        ("TEXTCOLOR",    (0,0), (-1,0), WHITE),
        ("FONTNAME",     (0,0), (-1,0), SANS),
        ("FONTSIZE",     (0,0), (-1,0), 8.5),
        ("LETTERSPACE",  (0,0), (-1,0), 2),
        ("ALIGN",        (0,0), (-1,0), "CENTER"),
        ("VALIGN",       (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",   (0,0), (-1,0), 10),
        ("BOTTOMPADDING",(0,0), (-1,0), 10),
        # Body rows
        ("FONTNAME",     (0,1), (-1,-1), SANS),
        ("FONTSIZE",     (0,1), (-1,-1), 9),
        ("TEXTCOLOR",    (0,1), (0,-1), DARK),
        ("TEXTCOLOR",    (1,1), (-1,-1), DARK),
        ("ALIGN",        (0,1), (0,-1), "LEFT"),
        ("ALIGN",        (1,1), (-1,-1), "CENTER"),
        ("TOPPADDING",   (0,1), (-1,-1), 8),
        ("BOTTOMPADDING",(0,1), (-1,-1), 8),
        ("LEFTPADDING",  (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
        # Alternating rows
        *[("BACKGROUND", (0,i), (-1,i), CREAM) for i in range(2, len(data), 2)],
        *[("BACKGROUND", (0,i), (-1,i), WHITE) for i in range(1, len(data), 2)],
        # Lines
        ("LINEBELOW",    (0,0), (-1,0), 0, GREEN_DARK),
        ("LINEBELOW",    (0,1), (-1,-1), 0.3, GREEN_LIGHT),
        ("BOX",          (0,0), (-1,-1), 0.5, GREEN),
    ])

    t = Table(data, colWidths=col_widths, rowHeights=None)
    t.setStyle(style)
    t_w, t_h = t.wrapOn(c, W - 6*cm, H)
    x = (W - t_w) / 2
    y = y_top - t_h
    t.drawOn(c, x, y)
    return y

# ════════════════════════════════════════════════════════════════════════════
# FUNDO SUAVE NO TOPO
c.setFillColor(CREAM)
c.rect(0, H-5.5*cm, W, 5.5*cm, fill=1, stroke=0)

# TOPO – logo text
c.setFont(SERIF, 38)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-2.8*cm, "PRIME")

c.setFont(SANS, 8)
c.setFillColor(DARK)
txt = "ESTÉTICA & SALÃO"
spaced = "  ".join(txt)
c.drawCentredString(W/2, H-3.6*cm, spaced)

draw_line(H-4.3*cm, color=GREEN, width=1)

c.setFont(SANS, 8)
c.setFillColor(DARK)
c.drawCentredString(W/2, H-4.9*cm, "Tabela de Preços")

# ── SECÇÃO 1 ────────────────────────────────────────────────────────────────
y = H - 6.4*cm
tag("Bem-estar & Corpo", y)
y -= 1.0*cm
section_title("Massagens", y)
y -= 0.5*cm
draw_line(y, color=GREEN_LIGHT)
y -= 0.7*cm

data1 = [
    ["Tratamento", "Preço"],
    ["Massagem Terapêutica", "50 €"],
    ["Massagem Modeladora",  "55 €"],
    ["Massagem Relaxante",   "55 €"],
    ["Drenagem Linfática",   "50 €"],
]
y = make_table(data1, y, col_widths=[9.5*cm, 4.5*cm])

# ── SECÇÃO 2 ────────────────────────────────────────────────────────────────
y -= 1.4*cm
tag("Estética Avançada", y)
y -= 1.0*cm
section_title("Caneta Pressurizada / Lipo sem Corte", y)
y -= 0.5*cm
draw_line(y, color=GREEN_LIGHT)
y -= 0.7*cm

data2 = [
    ["Tratamento", "Preço / Pacote"],
    ["Abdômen",            "250 € (5 sessões)"],
    ["Lipo de Papada",     "150 € (3 sessões)"],
    ["Skinbooster",        "150 €"],
    ["Limpeza de Pele",    "50 €"],
    ["Microagulhamento",   "50 € — pacote a combinar"],
    ["Rádio Frequência",   "45 € — pacote a combinar"],
    ["Jato de Plasma",     "35 € (1 área)"],
]
y = make_table(data2, y, col_widths=[9.5*cm, 6*cm])

# ── RODAPÉ ───────────────────────────────────────────────────────────────────
draw_line(2.8*cm, color=GREEN_LIGHT)
c.setFont(SANS, 7.5)
c.setFillColor(DARK)
c.drawCentredString(W/2, 2.1*cm, "Os preços apresentados são por sessão, salvo indicação em contrário.")
c.setFont(SANS, 7.5)
c.setFillColor(DARK)
c.drawCentredString(W/2, 1.4*cm, "PRIME Estética & Salão  ·  Porto")

c.save()
print(f"\nPDF gerado: {OUT}")
