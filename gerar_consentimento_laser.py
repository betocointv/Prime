import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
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

OUT = os.path.join(os.path.dirname(__file__), "PRIME_Consentimento_Laser.pdf")

# ── Estilos ───────────────────────────────────────────────────────────────────
def S(name, **kw):
    return ParagraphStyle(name, **kw)

st_doc_title = S("doc_title",
    fontName=SANS_BOLD, fontSize=9.5, textColor=WHITE,
    alignment=TA_CENTER, spaceAfter=0,
    backColor=GREEN,
    borderPadding=(6, 12, 6, 12))

st_section = S("section",
    fontName=SANS_BOLD, fontSize=8.5, textColor=GREEN_DARK,
    spaceBefore=10, spaceAfter=4, leading=14)

st_body = S("body",
    fontName=SANS, fontSize=8.5, textColor=DARK,
    alignment=TA_JUSTIFY, leading=14, spaceAfter=4)

st_body_bold = S("body_bold",
    fontName=SANS_BOLD, fontSize=8.5, textColor=DARK,
    alignment=TA_JUSTIFY, leading=14, spaceAfter=4)

st_bullet = S("bullet",
    fontName=SANS, fontSize=8.5, textColor=DARK,
    leftIndent=14, bulletIndent=4,
    leading=13, spaceAfter=2)

st_sign = S("sign",
    fontName=SANS, fontSize=8.5, textColor=DARK,
    leading=20, spaceAfter=0)

st_sign_bold = S("sign_bold",
    fontName=SANS_BOLD, fontSize=8, textColor=DARK,
    leading=14, spaceAfter=0)

# ── Canvas: cabeçalho e rodapé ────────────────────────────────────────────────
def header_footer(canvas, doc):
    canvas.saveState()

    # Fundo cream no topo
    canvas.setFillColor(CREAM)
    canvas.rect(0, H - 5*cm, W, 5*cm, fill=1, stroke=0)

    # PRIME
    canvas.setFont(SERIF, 32)
    canvas.setFillColor(DARK)
    canvas.drawCentredString(W/2, H - 2.1*cm, "PRIME")

    # ESTÉTICA & SALÃO
    canvas.setFont(SANS_BOLD, 7.5)
    canvas.setFillColor(DARK)
    canvas.drawCentredString(W/2, H - 2.8*cm, "  ".join("ESTÉTICA & SALÃO"))

    # Linha verde
    canvas.setStrokeColor(GREEN)
    canvas.setLineWidth(1)
    canvas.line(2.5*cm, H - 3.4*cm, W - 2.5*cm, H - 3.4*cm)

    # Tecnóloga
    canvas.setFont(SANS_BOLD, 8)
    canvas.setFillColor(GREEN_DARK)
    canvas.drawCentredString(W/2, H - 4.0*cm, "Tecnóloga Leila Barbara")

    # Rodapé
    canvas.setStrokeColor(GREEN_LIGHT)
    canvas.setLineWidth(0.5)
    canvas.line(2.5*cm, 2.2*cm, W - 2.5*cm, 2.2*cm)
    canvas.setFont(SANS_BOLD, 7)
    canvas.setFillColor(DARK)
    canvas.drawCentredString(W/2, 1.5*cm, "PRIME Estética & Salão  ·  Porto")

    canvas.restoreState()

# ── Documento ─────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    topMargin=5.4*cm,
    bottomMargin=2.8*cm,
    leftMargin=2.5*cm,
    rightMargin=2.5*cm,
)

story = []

# Título do documento
story.append(Paragraph(
    "FICHA DE CONSENTIMENTO INFORMADO — DEPILAÇÃO A LASER",
    st_doc_title
))
story.append(Spacer(1, 10))

# ── DADOS DA CLIENTE ──────────────────────────────────────────────────────────
campos = [
    ["Nome da Cliente:", "Data de Nascimento:  __ / __ / ____"],
    ["Documento / BI / CC:", "Telefone:"],
    ["Data do Procedimento:  __ / __ / ____", ""],
]
campo_style = TableStyle([
    ("FONTNAME",      (0,0), (-1,-1), SANS_BOLD),
    ("FONTSIZE",      (0,0), (-1,-1), 8.5),
    ("TEXTCOLOR",     (0,0), (-1,-1), DARK),
    ("VALIGN",        (0,0), (-1,-1), "BOTTOM"),
    ("TOPPADDING",    (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LINEBELOW",     (0,0), (0,0), 0.4, DARK),
    ("LINEBELOW",     (1,0), (1,0), 0.4, DARK),
    ("LINEBELOW",     (0,1), (0,1), 0.4, DARK),
    ("LINEBELOW",     (1,1), (1,1), 0.4, DARK),
    ("LINEBELOW",     (0,2), (0,2), 0.4, DARK),
])
t_campos = Table(campos, colWidths=[8*cm, 8.6*cm])
t_campos.setStyle(campo_style)
story.append(t_campos)
story.append(Spacer(1, 10))

# ── INTRODUÇÃO ────────────────────────────────────────────────────────────────
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=6))
story.append(Paragraph(
    "Eu, <u>______________________________</u>, declaro que fui devidamente informada sobre "
    "o procedimento de depilação a laser, os seus benefícios, cuidados, possíveis riscos e contraindicações.",
    st_body
))

# ── SECÇÃO 1 ─────────────────────────────────────────────────────────────────
story.append(Paragraph("1.  DECLARAÇÃO DE CONSENTIMENTO", st_section))
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=5))
story.append(Paragraph(
    "Declaro que compreendo que a depilação a laser é um procedimento estético destinado à redução progressiva "
    "dos pelos, podendo ser necessárias várias sessões para obtenção dos resultados desejados.",
    st_body
))
story.append(Paragraph(
    "Fui informada de que os resultados podem variar de pessoa para pessoa, de acordo com o tipo de pele, "
    "cor e espessura dos pelos, fatores hormonais e cuidados antes e após o procedimento.",
    st_body
))

# ── SECÇÃO 2 ─────────────────────────────────────────────────────────────────
story.append(Paragraph("2.  PRECAUÇÕES E CUIDADOS ANTES DO PROCEDIMENTO", st_section))
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=5))
story.append(Paragraph("Declaro estar ciente de que devo:", st_body_bold))
for b in [
    "Não me expor ao sol ou bronzeamento artificial por pelo menos 7 a 15 dias antes da sessão;",
    "Não utilizar cremes autobronzeadores;",
    "Não arrancar os pelos com cera, pinça ou linha por pelo menos 20 a 30 dias antes;",
    "Apenas raspar os pelos com lâmina, conforme orientação profissional;",
    "Informar sobre uso de medicamentos, especialmente antibióticos, isotretinoína, ácidos ou medicamentos fotossensibilizantes;",
    "Informar se estou grávida, a amamentar ou com alterações hormonais;",
    "Informar qualquer alergia, doença de pele, feridas, irritações ou infeções na área a tratar.",
]:
    story.append(Paragraph(f"• &nbsp; {b}", st_bullet))

# ── SECÇÃO 3 ─────────────────────────────────────────────────────────────────
story.append(Paragraph("3.  CUIDADOS APÓS O PROCEDIMENTO", st_section))
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=5))
story.append(Paragraph("Declaro estar ciente de que devo:", st_body_bold))
for b in [
    "Evitar exposição solar por 7 a 15 dias após a sessão;",
    "Utilizar protetor solar diariamente na área exposta;",
    "Não usar produtos com álcool, ácidos ou esfoliantes nas primeiras 48 horas;",
    "Evitar sauna, banho muito quente e piscina nas primeiras 24 a 48 horas;",
    "Não coçar nem esfregar a área tratada;",
    "Seguir todas as orientações fornecidas pela profissional responsável.",
]:
    story.append(Paragraph(f"• &nbsp; {b}", st_bullet))

# ── SECÇÃO 4 (pode ir para página seguinte) ───────────────────────────────────
story.append(Paragraph("4.  POSSÍVEIS REAÇÕES E RISCOS", st_section))
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=5))
story.append(Paragraph(
    "Fui informada de que podem ocorrer reações temporárias, tais como:", st_body
))
for b in [
    "Vermelhidão;",
    "Ardor leve;",
    "Sensibilidade;",
    "Inchaço local;",
    "Pequenas crostas;",
    "Alteração temporária da pigmentação da pele.",
]:
    story.append(Paragraph(f"• &nbsp; {b}", st_bullet))
story.append(Paragraph(
    "Compreendo que, embora todos os cuidados sejam tomados, podem ocorrer reações adversas, "
    "especialmente se as recomendações não forem seguidas.",
    st_body
))

# ── SECÇÃO 5 ─────────────────────────────────────────────────────────────────
story.append(Paragraph("5.  DECLARAÇÃO FINAL", st_section))
story.append(HRFlowable(width="100%", thickness=0.4, color=GREEN_LIGHT, spaceAfter=5))
story.append(Paragraph(
    "Declaro que todas as minhas dúvidas foram esclarecidas e autorizo, de livre e espontânea vontade, "
    "a realização do procedimento de depilação a laser.",
    st_body
))

story.append(Spacer(1, 20))

# ── ASSINATURAS — apenas linhas de assinatura, sem linha abaixo da data ───────
sign_data = [
    [
        Paragraph("Assinatura da Cliente: <u>" + "_" * 38 + "</u>", st_sign),
        Paragraph("Data:  __ / __ / ____", st_sign),        # sem linha extra
    ],
    [
        Paragraph(
            "Assinatura da Profissional: <u>" + "_" * 32 + "</u><br/>"
            "<font size='7' color='#6d8a64'>Tecnóloga Leila Barbara</font>",
            st_sign
        ),
        Paragraph("", st_sign),
    ],
]
sign_table = Table(sign_data, colWidths=[9.5*cm, 7.1*cm])
sign_table.setStyle(TableStyle([
    ("VALIGN",       (0,0), (-1,-1), "TOP"),
    ("TOPPADDING",   (0,0), (-1,-1), 10),
    ("BOTTOMPADDING",(0,0), (-1,-1), 8),
]))
story.append(sign_table)

# ── BUILD ─────────────────────────────────────────────────────────────────────
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(f"PDF gerado: {OUT}")
