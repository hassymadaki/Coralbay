"""
Generate CORALBAY Brand Collection Detail Booklet as PDF
This script creates a professional 8-page fillable PDF booklet
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Line
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfgen import canvas
from io import BytesIO

# Create PDF
pdf_path = "CORALBAY_Brand_Collection_Booklet.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter, topMargin=0.4*inch, bottomMargin=0.3*inch, 
                       leftMargin=0.5*inch, rightMargin=0.5*inch)

story = []
styles = getSampleStyleSheet()

# Custom styles
brand_style = ParagraphStyle(
    'BrandTitle',
    parent=styles['Heading1'],
    fontSize=28,
    textColor=colors.black,
    alignment=TA_CENTER,
    spaceAfter=6,
    letterSpacing=4,
    fontName='Helvetica-Bold'
)

section_style = ParagraphStyle(
    'SectionTitle',
    parent=styles['Normal'],
    fontSize=11,
    textColor=colors.HexColor('#666666'),
    alignment=TA_CENTER,
    letterSpacing=2,
    fontName='Helvetica'
)

label_style = ParagraphStyle(
    'Label',
    parent=styles['Normal'],
    fontSize=9,
    textColor=colors.black,
    fontName='Helvetica-Bold',
    spaceAfter=3,
    letterSpacing=0.5
)

normal_style = ParagraphStyle(
    'Normal',
    parent=styles['Normal'],
    fontSize=10,
    fontName='Helvetica',
    spaceAfter=6
)

def add_header(title):
    """Add CORALBAY header to each page"""
    story.append(Paragraph("CORALBAY", brand_style))
    story.append(Paragraph(title, section_style))
    story.append(Spacer(1, 0.15*inch))
    story.append(Line(0.5*inch, 0, 7.5*inch, 0, strokeWidth=2, strokeColor=colors.black))
    story.append(Spacer(1, 0.2*inch))

def add_fill_line(label_text, width=7.5):
    """Add a label with fill-in line"""
    story.append(Paragraph(label_text, label_style))
    story.append(Line(0.5*inch, 0, 0.5*inch + width*inch, 0, strokeWidth=1, strokeColor=colors.black))
    story.append(Spacer(1, 0.15*inch))

def add_two_column_lines(label1, label2):
    """Add two columns of fill-in lines"""
    data = [
        [Paragraph(label1, label_style), Paragraph(label2, label_style)],
        [Line(0, 0, 3.5*inch, 0, strokeWidth=1, strokeColor=colors.black),
         Line(0, 0, 3.5*inch, 0, strokeWidth=1, strokeColor=colors.black)]
    ]
    table = Table(data, colWidths=[3.75*inch, 3.75*inch])
    table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0, colors.white),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.15*inch))

def add_divider():
    """Add section divider"""
    story.append(Spacer(1, 0.1*inch))
    story.append(Line(0.5*inch, 0, 7.5*inch, 0, strokeWidth=0.5, strokeColor=colors.HexColor('#cccccc')))
    story.append(Spacer(1, 0.15*inch))

def add_page_number(page_num):
    """Add page number"""
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(f"Page {page_num}", ParagraphStyle(
        'PageNum',
        parent=styles['Normal'],
        fontSize=8,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#999999')
    )))

# ============ PAGE 1: COLLECTION OVERVIEW ============
add_header("COLLECTION DETAILS")

add_fill_line("COLLECTION NAME", 7.5)
add_divider()

add_two_column_lines("SEASON / YEAR", "LAUNCH DATE")
add_divider()

add_fill_line("COLLECTION THEME / INSPIRATION", 7.5)
add_fill_line("", 7.5)
add_divider()

add_two_column_lines("TARGET MARKET / DEMOGRAPHICS", "PRICE POINT")
add_divider()

add_two_column_lines("DESIGN DIRECTOR / BRAND", "DESIGN TEAM")

add_page_number(1)
story.append(PageBreak())

# ============ PAGE 2: DESIGN DETAILS ============
add_header("DESIGN SPECIFICATIONS")

add_fill_line("GARMENT STYLE NAME", 7.5)
add_divider()

# Checkbox tables
checkbox_data = [
    ["☐ Dress", "☐ Abaya"],
    ["☐ Shirt", "☐ Kaftan"],
    ["☐ Blouse", "☐ Other: _______"],
]
checkbox_table = Table(checkbox_data, colWidths=[3.75*inch, 3.75*inch])
checkbox_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))

story.append(Paragraph("GARMENT TYPE", label_style))
story.append(checkbox_table)
story.append(Spacer(1, 0.1*inch))

story.append(Paragraph("SILHOUETTE", label_style))
silhouette_data = [
    ["☐ A-Line", "☐ Oversized"],
    ["☐ Fitted", "☐ Wrap"],
    ["☐ Shift", "☐ Other: _______"],
]
silhouette_table = Table(silhouette_data, colWidths=[3.75*inch, 3.75*inch])
silhouette_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(silhouette_table)
add_divider()

add_fill_line("NECKLINE STYLE", 7.5)
add_two_column_lines("SLEEVE TYPE", "SLEEVE OPENING")
add_divider()

add_fill_line("FRONT CLOSURE / DETAILS", 7.5)
add_fill_line("BACK DETAILS", 7.5)
add_fill_line("HEM STYLE", 7.5)

add_page_number(2)
story.append(PageBreak())

# ============ PAGE 3: TECHNICAL MEASUREMENTS ============
add_header("MEASUREMENTS & SIZE CHART")

# Size chart table
size_data = [
    ["SIZE", "XS", "S", "M", "L", "XL", "XXL"],
    ["CHEST", "_____", "_____", "_____", "_____", "_____", "_____"],
    ["WAIST", "_____", "_____", "_____", "_____", "_____", "_____"],
    ["HIP", "_____", "_____", "_____", "_____", "_____", "_____"],
    ["LENGTH", "_____", "_____", "_____", "_____", "_____", "_____"],
    ["SLEEVE", "_____", "_____", "_____", "_____", "_____", "_____"],
]
size_table = Table(size_data, colWidths=[1*inch, 1.05*inch]*6/2)
size_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f0f0f0')),
    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#999999')),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
]))
story.append(size_table)
add_divider()

add_two_column_lines("SIZE RANGE OFFERED", "FIT DESCRIPTION")

add_page_number(3)
story.append(PageBreak())

# ============ PAGE 4: FABRIC SPECIFICATIONS ============
add_header("FABRIC SPECIFICATIONS")

add_fill_line("FABRIC NAME / TYPE", 7.5)
add_divider()

add_two_column_lines("FIBER COMPOSITION", "WEIGHT (GSM)")

story.append(Paragraph("DRAPE QUALITY", label_style))
drape_data = [["☐ Light", "☐ Medium", "☐ Heavy"]]
drape_table = Table(drape_data, colWidths=[2.5*inch, 2.5*inch, 2.5*inch])
drape_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(drape_table)
story.append(Spacer(1, 0.1*inch))

story.append(Paragraph("STRETCH", label_style))
stretch_data = [["☐ None", "☐ 2-Way", "☐ 4-Way"]]
stretch_table = Table(stretch_data, colWidths=[2.5*inch, 2.5*inch, 2.5*inch])
stretch_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(stretch_table)
add_divider()

story.append(Paragraph("CARE INSTRUCTIONS", label_style))
care_data = [["☐ Machine Wash", "☐ Hand Wash", "☐ Dry Clean Only"]]
care_table = Table(care_data, colWidths=[2.5*inch, 2.5*inch, 2.5*inch])
care_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(care_table)
story.append(Spacer(1, 0.1*inch))
add_fill_line("ADDITIONAL CARE NOTES", 7.5)
add_divider()

add_two_column_lines("FABRIC SUPPLIER", "COUNTRY OF ORIGIN")

add_page_number(4)
story.append(PageBreak())

# ============ PAGE 5: COLOR PALETTE ============
add_header("COLOR PALETTE")

story.append(Paragraph("PRIMARY COLORS - Draw or paste color swatches below", label_style))

# Color boxes
color_boxes = [
    ["[COLOR 1]", "[COLOR 2]"],
    ["[COLOR 3]", "[COLOR 4]"],
]
color_table = Table(color_boxes, colWidths=[3.5*inch, 3.5*inch], rowHeights=[1.2*inch, 1.2*inch])
color_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BORDER', (0, 0), (-1, -1), 1, colors.HexColor('#999999')),
    ('LEFTPADDING', (0, 0), (-1, -1), 5),
    ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ('TOPPADDING', (0, 0), (-1, -1), 5),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
]))
story.append(color_table)
story.append(Spacer(1, 0.15*inch))
add_divider()

story.append(Paragraph("COLOR NAMES & CODES", label_style))
add_fill_line("Color 1: ________________________  Hex/Pantone: ______________", 7.5)
add_fill_line("Color 2: ________________________  Hex/Pantone: ______________", 7.5)
add_fill_line("Color 3: ________________________  Hex/Pantone: ______________", 7.5)
add_fill_line("Color 4: ________________________  Hex/Pantone: ______________", 7.5)

add_page_number(5)
story.append(PageBreak())

# ============ PAGE 6: PRODUCTION DETAILS ============
add_header("PRODUCTION & CONSTRUCTION")

add_two_column_lines("PRODUCTION LOCATION", "PRODUCTION FACILITY")
add_two_column_lines("MONTHLY CAPACITY", "LEAD TIME (WEEKS)")
add_divider()

add_fill_line("SEAM TYPE / FINISH", 7.5)
add_fill_line("THREAD COLOR & TYPE", 7.5)
add_fill_line("CLOSURES (BUTTONS / ZIPPERS / SNAPS)", 7.5)
add_divider()

story.append(Paragraph("PACKAGING", label_style))
story.append(Paragraph("☐ Poly Bag    ☐ Branded Box    ☐ Tissue Wrap    ☐ Other: ___________", normal_style))
add_fill_line("UNITS PER CARTON / CARTON WEIGHT", 7.5)
add_divider()

add_two_column_lines("UNIT COST", "WHOLESALE PRICE")

add_page_number(6)
story.append(PageBreak())

# ============ PAGE 7: QUALITY & SUSTAINABILITY ============
add_header("QUALITY & SUSTAINABILITY")

story.append(Paragraph("QUALITY CONTROL CHECKPOINTS", label_style))
qc_data = [
    ["☐ Fabric Inspection", "☐ Seam Quality"],
    ["☐ Pattern Accuracy", "☐ Color Consistency"],
    ["☐ Cutting Accuracy", "☐ Final Packaging"],
]
qc_table = Table(qc_data, colWidths=[3.75*inch, 3.75*inch])
qc_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(qc_table)
add_divider()

story.append(Paragraph("CERTIFICATIONS", label_style))
cert_data = [
    ["☐ GOTS (Organic)", "☐ Fair Trade"],
    ["☐ OEKO-TEX", "☐ B Corp"],
    ["☐ Other: ___________", ""],
]
cert_table = Table(cert_data, colWidths=[3.75*inch, 3.75*inch])
cert_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0, colors.white),
]))
story.append(cert_table)
add_divider()

add_fill_line("SUSTAINABILITY PRACTICES", 7.5)
add_fill_line("", 7.5)

add_page_number(7)
story.append(PageBreak())

# ============ PAGE 8: NOTES & APPROVALS ============
add_header("NOTES & APPROVALS")

story.append(Paragraph("SPECIAL INSTRUCTIONS / NOTES", label_style))
add_fill_line("", 7.5)
add_fill_line("", 7.5)
add_fill_line("", 7.5)
add_divider()

story.append(Paragraph("DESIGN DIRECTOR APPROVAL", label_style))
add_fill_line("SIGNATURE", 7.5)
add_two_column_lines("NAME", "DATE")
add_divider()

story.append(Paragraph("PRODUCTION MANAGER APPROVAL", label_style))
add_fill_line("SIGNATURE", 7.5)
add_two_column_lines("NAME", "DATE")
add_divider()

story.append(Paragraph("BRAND MANAGER APPROVAL", label_style))
add_fill_line("SIGNATURE", 7.5)
add_two_column_lines("NAME", "DATE")

add_page_number(8)

# Build PDF
doc.build(story)
print(f"✓ PDF created successfully: {pdf_path}")
