from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

SAGE  = colors.HexColor('#93a889')
WHITE = colors.white
LIGHT = colors.HexColor('#f5f5f3')
DARK  = colors.HexColor('#1a1a1a')
MUTED = colors.HexColor('#555555')

doc = SimpleDocTemplate(
    "PRIME - Depilacao Cera.pdf",
    pagesize=A4,
    leftMargin=18*mm, rightMargin=18*mm,
    topMargin=14*mm, bottomMargin=14*mm
)

s_title   = ParagraphStyle('t', fontName='Times-Bold',   fontSize=38, textColor=DARK, alignment=TA_CENTER, leading=52, spaceAfter=5)
s_sub     = ParagraphStyle('s', fontName='Times-Roman',  fontSize=8.5,textColor=DARK, alignment=TA_CENTER, leading=14, spaceAfter=3)
s_section = ParagraphStyle('sc',fontName='Times-Italic', fontSize=11, textColor=DARK, spaceAfter=4, spaceBefore=10)
s_note    = ParagraphStyle('n', fontName='Times-Italic', fontSize=8,  textColor=MUTED, spaceBefore=2, spaceAfter=8)
s_footer  = ParagraphStyle('f', fontName='Times-Roman',  fontSize=8,  textColor=MUTED, alignment=TA_LEFT)

def make_table(data, col_widths):
    nrows = len(data)
    ts = TableStyle([
        ('BACKGROUND',   (0,0),  (-1,0),  SAGE),
        ('TEXTCOLOR',    (0,0),  (-1,0),  WHITE),
        ('FONTNAME',     (0,0),  (-1,0),  'Times-Bold'),
        ('FONTSIZE',     (0,0),  (-1,0),  9),
        ('ALIGN',        (0,0),  (-1,0),  'CENTER'),
        ('TOPPADDING',   (0,0),  (-1,-1), 5),
        ('BOTTOMPADDING',(0,0),  (-1,-1), 5),
        ('LEFTPADDING',  (0,0),  (-1,-1), 8),
        ('RIGHTPADDING', (0,0),  (-1,-1), 8),
        ('FONTNAME',     (0,1),  (-1,-1), 'Times-Bold'),
        ('FONTSIZE',     (0,1),  (-1,-1), 9),
        ('TEXTCOLOR',    (0,1),  (-1,-1), DARK),
        ('ALIGN',        (-1,1), (-1,-1), 'RIGHT'),
        ('ALIGN',        (0,1),  (-2,-1), 'LEFT'),
        ('LINEBELOW',    (0,0),  (-1,-1), 0.3, colors.HexColor('#dddddd')),
    ])
    for i in range(1, nrows):
        bg = LIGHT if i % 2 == 0 else WHITE
        ts.add('BACKGROUND', (0,i), (-1,i), bg)
    t = Table(data, colWidths=col_widths)
    t.setStyle(ts)
    return t

cw = [120*mm, 45*mm]

from reportlab.platypus import KeepTogether

story = []
story.append(Spacer(1, 4*mm))
story.append(Paragraph("PRIME", s_title))
story.append(Paragraph("E  S  T  É  T  I  C  A    &amp;    S  A  L  Ã  O", s_sub))
story.append(Spacer(1, 3*mm))
story.append(HRFlowable(width="100%", thickness=0.5, color=DARK, spaceAfter=10))
story.append(Paragraph("Depilação a Cera", s_section))
story.append(Spacer(1, 2*mm))

fem = [
    ['Depilação Feminina', 'Preço'],
    ['Buço', '8 €'],
    ['Rosto', '20 €'],
    ['Axilas', '15 €'],
    ['Nariz', '8 €'],
    ['Virilha Biquíni', '25 €'],
    ['Virilha Completa', '35 € a 45 €'],
    ['Braço', '25 €'],
    ['Barriga', '20 €'],
    ['Meia Perna', '25 €'],
    ['Perna Inteira', '35 €'],
    ['Depilação Completa *', '70 €'],
]
story.append(make_table(fem, cw))
story.append(Paragraph("* Buço, axilas, virilha completa e perna completa", s_note))
story.append(Spacer(1, 4*mm))

masc = [
    ['Depilação Masculina', 'Preço'],
    ['Nariz', '8 €'],
    ['Axilas', '20 €'],
    ['Braço', '35 €'],
    ['Peito e Barriga', '40 €'],
    ['Costas', '35 €'],
    ['Meia Perna', '30 €'],
    ['Perna Completa', '50 €'],
    ['Depilação Completa *', '90 €'],
]
story.append(make_table(masc, cw))
story.append(Paragraph("* Axilas, braços, peito e barriga, costas e perna completa", s_note))

story.append(Spacer(1, 10*mm))
story.append(HRFlowable(width="100%", thickness=0.3, color=colors.HexColor('#cccccc'), spaceAfter=4))
story.append(Paragraph("PRIME Estética &amp; Salão · Porto", s_footer))

doc.build(story)
print("PDF gerado.")
