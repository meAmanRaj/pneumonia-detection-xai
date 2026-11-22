#!/usr/bin/env python3
"""
Complete PDF Generator for Bennett University SCSET Capstone Project Report.
Uses ReportLab 5.x to build an official, publication-quality PDF matching the exact template layout,
typography, image embeddings, alignments, and pagination.
"""

import os
import sys
import xml.sax.saxutils as saxutils
from PIL import Image as PILImage

from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

BASE_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai"
FIGURES_DIR = os.path.join(BASE_DIR, "reports/figures")
BRAIN_DIR = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca"
OUTPUT_PDF = os.path.join(BASE_DIR, "reports/Bennett_University_Team25_Pneumonia_Detection_Project_Report.pdf")
BRAIN_PDF = os.path.join(BRAIN_DIR, "Bennett_University_Team25_Pneumonia_Detection_Project_Report.pdf")

# Define Two-Pass Canvas for Accurate Header/Footer and Roman/Arabic Pagination
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        p = self._pageNumber
        if p == 1:
            return  # Cover page: no headers or footers
        elif p <= 9:
            # Front matter: Roman numerals ii to ix
            romans = ['', 'i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix']
            val = romans[p] if p < len(romans) else str(p)
            self.setFont('Helvetica', 10)
            self.drawCentredString(306, 36, val)
        else:
            # Body matter: Arabic numerals starting at 1 on Intro
            arabic = str(p - 9)
            self.setFont('Helvetica', 10)
            self.drawCentredString(306, 36, arabic)
            
            # Running header
            self.setFont('Helvetica-Oblique', 8.5)
            self.drawString(54, 756, 'Bennett University SCSET | Capstone Project Report | Team 25')
            self.setStrokeColor(colors.HexColor('#CBD5E1'))
            self.setLineWidth(0.6)
            self.line(54, 750, 558, 750)

# Build custom paragraph styles
styles = getSampleStyleSheet()
base = styles['Normal']

style_cover_title = ParagraphStyle(
    'CoverTitle', parent=base, fontName='Helvetica-Bold', fontSize=13, leading=17, alignment=TA_CENTER, spaceAfter=6
)
style_cover_sub = ParagraphStyle(
    'CoverSub', parent=base, fontName='Helvetica-Bold', fontSize=10, leading=14, alignment=TA_CENTER, spaceAfter=4
)
style_cover_body = ParagraphStyle(
    'CoverBody', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_CENTER, spaceAfter=3
)

style_front_heading = ParagraphStyle(
    'FrontHeading', parent=base, fontName='Helvetica-Bold', fontSize=13, leading=17, alignment=TA_CENTER,
    spaceBefore=14, spaceAfter=14, keepWithNext=True
)
style_h1 = ParagraphStyle(
    'ReportH1', parent=base, fontName='Helvetica-Bold', fontSize=13, leading=17, alignment=TA_CENTER,
    spaceBefore=16, spaceAfter=10, keepWithNext=True
)
style_h2 = ParagraphStyle(
    'ReportH2', parent=base, fontName='Helvetica-Bold', fontSize=11, leading=15, alignment=TA_CENTER,
    spaceBefore=13, spaceAfter=7, keepWithNext=True
)
style_h3 = ParagraphStyle(
    'ReportH3', parent=base, fontName='Helvetica-Bold', fontSize=10, leading=14, alignment=TA_CENTER,
    spaceBefore=10, spaceAfter=5, keepWithNext=True
)

style_body = ParagraphStyle(
    'ReportBody', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_JUSTIFY,
    spaceBefore=2, spaceAfter=6
)
style_body_first_line = ParagraphStyle(
    'ReportBodyFirstLine', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_JUSTIFY,
    firstLineIndent=24, spaceBefore=2, spaceAfter=6
)
style_body_center = ParagraphStyle(
    'ReportBodyCenter', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_CENTER,
    spaceBefore=2, spaceAfter=6
)
style_body_right = ParagraphStyle(
    'ReportBodyRight', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_RIGHT,
    spaceBefore=1, spaceAfter=3
)

style_bullet = ParagraphStyle(
    'ReportBullet', parent=base, fontName='Helvetica', fontSize=9.5, leading=13.5, alignment=TA_JUSTIFY,
    leftIndent=20, firstLineIndent=-12, spaceBefore=2, spaceAfter=4
)

style_caption = ParagraphStyle(
    'ReportCaption', parent=base, fontName='Helvetica-Bold', fontSize=9, leading=12.5, alignment=TA_CENTER,
    spaceBefore=6, spaceAfter=10
)

style_th = ParagraphStyle(
    'ReportTH', parent=base, fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=colors.white, alignment=TA_CENTER
)
style_td = ParagraphStyle(
    'ReportTD', parent=base, fontName='Helvetica', fontSize=8, leading=10.5, alignment=TA_LEFT
)
style_td_center = ParagraphStyle(
    'ReportTDCenter', parent=base, fontName='Helvetica', fontSize=8, leading=10.5, alignment=TA_CENTER
)

b = []

def esc(t):
    return saxutils.escape(str(t))

def p(text, style=None, bold=False, italic=False, underline=False, align=None, page_break_before=False, space_after=120, space_before=0, first_line_indent=0, left_indent=0, size=None):
    if page_break_before:
        b.append(PageBreak())
        
    s_name = style
    if s_name == 'FrontHeading':
        p_style = style_front_heading
    elif align == 'center':
        p_style = style_body_center
    elif align == 'right':
        p_style = style_body_right
    elif first_line_indent > 0:
        p_style = style_body_first_line
    else:
        p_style = style_body
        
    formatted = esc(text)
    if bold: formatted = f"<b>{formatted}</b>"
    if italic: formatted = f"<i>{formatted}</i>"
    if underline: formatted = f"<u>{formatted}</u>"
    
    b.append(Paragraph(formatted, p_style))

def h(level, text, page_break=False):
    if page_break:
        b.append(PageBreak())
    
    formatted = f"<b><u>{esc(text)}</u></b>"
    if level == 1:
        b.append(Paragraph(formatted, style_h1))
    elif level == 2:
        b.append(Paragraph(formatted, style_h2))
    else:
        b.append(Paragraph(formatted, style_h3))

def bullet(text):
    b.append(Paragraph(f"&bull;&nbsp;&nbsp;{esc(text)}", style_bullet))

def tbl(headers, rows, col_widths=None):
    total_w = 504.0
    if col_widths:
        total_dxa = sum(col_widths)
        scaled_w = [cw * total_w / total_dxa for cw in col_widths]
    else:
        scaled_w = [total_w / len(headers)] * len(headers)
        
    data = []
    # Header row
    h_row = [Paragraph(f"<b>{esc(h)}</b>", style_th) for h in headers]
    data.append(h_row)
    
    # Body rows
    for r_idx, row in enumerate(rows):
        r_cells = []
        for c_idx, cell in enumerate(row):
            c_style = style_td_center if c_idx == 0 and len(str(cell)) <= 6 else style_td
            r_cells.append(Paragraph(esc(cell), c_style))
        data.append(r_cells)
        
    t = Table(data, colWidths=scaled_w, repeatRows=1)
    
    # Alternating row styling
    t_style = [
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
    ]
    for r_idx in range(1, len(data)):
        bg = colors.HexColor('#F8FAFC') if r_idx % 2 == 1 else colors.white
        t_style.append(('BACKGROUND', (0, r_idx), (-1, r_idx), bg))
        
    t.setStyle(TableStyle(t_style))
    b.append(Spacer(1, 4))
    b.append(t)
    b.append(Spacer(1, 6))

def cap(label, num, title):
    b.append(Paragraph(f"<b>{esc(label)} {num}: {esc(title)}</b>", style_caption))

def img_drawing(rId, cx, cy, doc_id, name, descr):
    img_map = {
        'rId7': 'bu_logo.png',
        'rId20': 'fig1_cxr_etiologies.png',
        'rId30': 'fig2_methodology.png',
        'rId31': 'fig3_gantt_chart.png',
        'rId32': 'fig4_architecture.png',
        'rId33': 'fig5_use_case.png',
        'rId34': 'fig6_class_diagram.png',
        'rId35': 'fig7_activity_diagram.png',
        'rId36': 'fig8_sequence_diagram.png',
        'rId37': 'fig9_data_architecture.png',
        'rId21': 'fig10_tab1_gradcam.png',
        'rId22': 'fig10_sidebar_settings.png',
        'rId23': 'fig11_tab2_treatment.png',
        'rId24': 'fig12_tab3_curb65.png',
    }
    fname = img_map.get(rId, 'bu_logo.png')
    p_img = os.path.join(FIGURES_DIR, fname)
    if not os.path.exists(p_img):
        p_img = os.path.join(BRAIN_DIR, fname)
        
    if os.path.exists(p_img):
        with PILImage.open(p_img) as pil_im:
            w_px, h_px = pil_im.size
            
        if rId == 'rId7':
            w_pt, h_pt = 180.0, 61.2
        elif rId == 'rId22': # Sidebar tall image
            h_pt = 300.0
            w_pt = w_px * (h_pt / h_px)
        else: # Standard landscape diagrams
            max_w, max_h = 480.0, 240.0
            scale = min(max_w / w_px, max_h / h_px)
            w_pt, h_pt = w_px * scale, h_px * scale
            
        b.append(Spacer(1, 4))
        b.append(RLImage(p_img, width=w_pt, height=h_pt, hAlign='CENTER'))
        b.append(Spacer(1, 4))

def make_dot_leader_table(items):
    """
    Constructs a two-column Table with mathematically aligned dot leaders and flush-right page numbers.
    Column 1: 460 pt (Title + dots)
    Column 2: 44 pt  (Page number, right-aligned)
    """
    available_w = 450.0
    dot_w = stringWidth('. ', 'Helvetica', 8.5)
    table_data = []
    
    for item in items:
        if len(item) == 3:
            title, page, level = item
        else:
            title, page = item
            level = 1
            
        font_name = 'Helvetica-Bold' if (level == 1 and not ('.' in title[:3] and not title.startswith('10.'))) else 'Helvetica'
        font_size = 8.5
        leading = 11.5
        indent_pts = (level - 1) * 14.0
        
        tw = stringWidth(title, font_name, font_size) + indent_pts
        num_dots = max(2, int((available_w - tw) / dot_w))
        dots_str = '. ' * num_dots
        
        indent_html = "&nbsp;&nbsp;&nbsp;&nbsp;" * (level - 1)
        if font_name == 'Helvetica-Bold':
            c1_html = f"{indent_html}<b>{esc(title)}</b> <font color='#64748B'>{dots_str}</font>"
            c1_style = ParagraphStyle('TOCBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=font_size, leading=leading, alignment=TA_LEFT)
            c2_style = ParagraphStyle('TOCPageBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=font_size, leading=leading, alignment=TA_RIGHT)
        else:
            c1_html = f"{indent_html}{esc(title)} <font color='#64748B'>{dots_str}</font>"
            c1_style = ParagraphStyle('TOCNorm', parent=styles['Normal'], fontName='Helvetica', fontSize=font_size, leading=leading, alignment=TA_LEFT)
            c2_style = ParagraphStyle('TOCPageNorm', parent=styles['Normal'], fontName='Helvetica', fontSize=font_size, leading=leading, alignment=TA_RIGHT)
            
        c1 = Paragraph(c1_html, c1_style)
        c2 = Paragraph(esc(page), c2_style)
        table_data.append([c1, c2])
        
    t = Table(table_data, colWidths=[460, 44])
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 1.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    return t

# =========================================================================
# ASSEMBLE REPORT CONTENT
# =========================================================================
print("Assembling ReportLab flowables...")

# COVER PAGE (Exactly 1 Page)
b.append(Spacer(1, 24))
b.append(Paragraph("<b>A PROJECT REPORT</b>", style_cover_title))
b.append(Spacer(1, 8))
b.append(Paragraph("<b>PNEUMONIA DETECTION FROM CHEST X-RAY IMAGES USING DEEP LEARNING</b>", style_cover_title))
b.append(Spacer(1, 14))
b.append(Paragraph("<b>BY</b>", style_cover_sub))
b.append(Spacer(1, 8))
b.append(Paragraph("<b>TEAM NO. 25</b>", style_cover_sub))
b.append(Spacer(1, 10))
b.append(Paragraph("AMAN RAJ (E23CSEU0928)", style_cover_body))
b.append(Paragraph("RAAGHAV SHARMA (E23CSEU0914)", style_cover_body))
b.append(Spacer(1, 30))

# Bennett University Logo (Centered, Minimized, No caption)
logo_path = os.path.join(FIGURES_DIR, "bu_logo.png")
if not os.path.exists(logo_path):
    logo_path = os.path.join(BRAIN_DIR, "bu_logo.png")
if os.path.exists(logo_path):
    b.append(RLImage(logo_path, width=170, height=57.8, hAlign='CENTER'))
    
b.append(Spacer(1, 36))
b.append(Paragraph("<b>SUBMITTED TO</b>", style_cover_sub))
b.append(Spacer(1, 8))
b.append(Paragraph("SCHOOL OF COMPUTER SCIENCE ENGINEERING AND TECHNOLOGY, BENNETT UNIVERSITY", style_cover_body))
b.append(Paragraph("GREATER NOIDA, 201310, UTTAR PRADESH, INDIA", style_cover_body))
b.append(Spacer(1, 20))
b.append(Paragraph("NOVEMBER 2026", style_cover_body))
b.append(PageBreak())

# DECLARATION (Own Page, ii, Centered Bold, Not Underlined - KeepTogether to prevent split)
decl_flowables = [
    Paragraph("<b>DECLARATION</b>", style_front_heading),
    Spacer(1, 14),
    Paragraph(
        "We hereby declare that the work which is being presented in the report entitled “Pneumonia Detection from Chest X-ray Images Using Deep Learning”, "
        "is an authentic record of our own work carried out during the period from August 2026 to November 2026 at the School of Computer Science Engineering and Technology, "
        "Bennett University, Greater Noida.", style_body_first_line
    ),
    Paragraph(
        "The matters and the results presented in this report have not been submitted by us for the award of any other degree elsewhere.",
        style_body_first_line
    ),
    Spacer(1, 45),
    Paragraph("Signature of Candidate", style_body_right),
    Spacer(1, 14),
    Paragraph("<b>Aman Raj</b>", style_body_right),
    Paragraph("(Enroll. No. E23CSEU0928)", style_body_right),
    Spacer(1, 12),
    Paragraph("<b>Raaghav Sharma</b>", style_body_right),
    Paragraph("(Enroll. No. E23CSEU0914)", style_body_right),
]
b.append(KeepTogether(decl_flowables))
b.append(PageBreak())

# ACKNOWLEDGEMENT (Own Page, iii, Centered Bold, Not Underlined - KeepTogether to prevent split)
ack_flowables = [
    Paragraph("<b>ACKNOWLEDGEMENT</b>", style_front_heading),
    Spacer(1, 14),
    Paragraph(
        "We would like to take this opportunity to express our deepest gratitude to our mentor, Sarthak Mishra, "
        "for guiding, supporting and helping us in every possible way. His critical feedback on deep learning architectures, Explainable AI principles, "
        "and clinical diagnostic rigor has been fundamental to the successful execution of our research and implementation. "
        "We would also like to express our deepest gratitude to the Honorable Vice Chancellor of Bennett University, to Dr. Abhay Bansal (Dean, SCSET), the Head of Department, faculty members and friends "
        "who helped us in the successful completion of this capstone project.", style_body_first_line
    ),
    Spacer(1, 45),
    Paragraph("Signature of Candidate", style_body_right),
    Spacer(1, 14),
    Paragraph("<b>Aman Raj</b>", style_body_right),
    Paragraph("(Enroll. No. E23CSEU0928)", style_body_right),
    Spacer(1, 12),
    Paragraph("<b>Raaghav Sharma</b>", style_body_right),
    Paragraph("(Enroll. No. E23CSEU0914)", style_body_right),
]
b.append(KeepTogether(ack_flowables))
b.append(PageBreak())

# TABLE OF CONTENTS (Own Page, iv, Centered Bold, Not Underlined, Aligned Page Numbers)
b.append(Paragraph("<b>TABLE OF CONTENTS</b>", style_front_heading))
b.append(Spacer(1, 6))
toc_items = [
    ("LIST OF TABLES", "vi", 1),
    ("LIST OF FIGURES", "vii", 1),
    ("LIST OF ABBREVIATIONS", "viii", 1),
    ("ABSTRACT", "ix", 1),
    ("1. INTRODUCTION", "1", 1),
    ("1.1. Problem Statement", "1", 2),
    ("2. BACKGROUND RESEARCH", "3", 1),
    ("2.1. Proposed System", "3", 2),
    ("2.2. Goals and Objectives", "4", 2),
    ("3. PROBLEM DOMAIN IDENTIFICATION AND ANALYSIS", "5", 1),
    ("3.1. Domain Overview", "5", 2),
    ("3.2. Problem Identification", "5", 2),
    ("3.3. Analysis of the Problem", "6", 2),
    ("3.4. Scope and Constraints", "7", 2),
    ("4. REVIEW OF EXISTING SYSTEMS AND PROJECT FEASIBILITY", "8", 1),
    ("4.1. Review of Existing Systems", "8", 2),
    ("4.2. Gap Analysis", "9", 2),
    ("4.3. Project Feasibility", "9", 2),
    ("5. OBJECTIVES AND METHODOLOGY OF THE PROPOSED WORK", "11", 1),
    ("5.1. Objectives of the Proposed Work", "11", 2),
    ("5.2. Methodology", "11", 2),
    ("5.3. Tools, Techniques and Data", "13", 2),
    ("5.4. Evaluation Plan", "13", 2),
    ("6. PROJECT PLANNING", "14", 1),
    ("6.1. Project Lifecycle", "14", 2),
    ("6.2. Project Setup", "15", 2),
    ("6.3. Stakeholders", "16", 2),
    ("6.4. Project Resources", "16", 2),
    ("6.5. Assumptions", "17", 2),
    ("7. PROJECT TRACKING", "18", 1),
    ("7.1. Tracking", "18", 2),
    ("7.2. Communication Plan", "18", 2),
    ("7.3. Deliverables", "20", 2),
    ("8. INTRODUCTION TO SYSTEM ANALYSIS AND DESIGN", "21", 1),
    ("8.1. Overall Description", "21", 2),
    ("8.2. Users and Roles", "21", 2),
    ("8.3. Design Diagrams / UML Workflows", "22", 2),
    ("9. USER INTERFACE", "28", 1),
    ("9.1. UI Description", "28", 2),
    ("9.2. UI Mockups", "29", 2),
    ("10. ALGORITHMS / PSEUDO CODE OF CORE FUNCTIONALITY", "30", 1),
    ("10.1. Algorithm 1: Grad-CAM Saliency Calculation", "30", 2),
    ("10.2. Algorithm 2: Thoracic Radiomic Opacity Analysis", "31", 2),
    ("10.3. Algorithm 3: CURB-65 Severity Triage & PDF Report Assembly", "32", 2),
    ("11. RELEVANCE OF ALGORITHMS / TECHNIQUES", "33", 1),
    ("11.1. Selection Rationale", "33", 2),
    ("11.2. Comparative Analysis", "34", 2),
    ("11.3. Complexity, Scalability and Limitations", "35", 2),
    ("12. SYNCHRONIZATION OF PROJECT DESIGN & IMPLEMENTATION", "36", 1),
    ("12.1. Design-to-Implementation Mapping", "36", 2),
    ("12.2. Deviations from the Design", "36", 2),
    ("12.3. Maintaining Consistency", "37", 2),
    ("13. IMPLEMENTATION & DEMONSTRATION OF MODULES", "38", 1),
    ("13.1. Implementation Environment", "38", 2),
    ("13.2. Module-wise Implementation", "38", 2),
    ("13.3. Integration and Demonstration", "40", 2),
    ("13.4. Testing and Results", "41", 2),
    ("14. PROJECT CLOSURE", "42", 1),
    ("14.1. Goals / Vision", "42", 2),
    ("14.2. Delivered Solution", "42", 2),
    ("14.3. Remaining Work", "43", 2),
    ("REFERENCES", "44", 1)
]
b.append(make_dot_leader_table(toc_items))
b.append(PageBreak())

# LIST OF TABLES (Own Page, vi, Centered Bold & Underlined)
b.append(Paragraph("<b><u>LIST OF TABLES</u></b>", style_h1))
b.append(Spacer(1, 8))
lot_items = [
    ("Table 1: Goals and Objectives", "4"),
    ("Table 2: Identified Problems", "5"),
    ("Table 3: Project Scope and Constraints", "7"),
    ("Table 4: Comparison of Existing Systems", "8"),
    ("Table 5: Feasibility Analysis", "10"),
    ("Table 6: Objective–Method Mapping", "12"),
    ("Table 7: Evaluation Metrics", "13"),
    ("Table 8: Project Setup Decisions", "15"),
    ("Table 9: Project Stakeholders", "16"),
    ("Table 10: Project Resources", "16"),
    ("Table 11: Project Assumptions", "17"),
    ("Table 12: Tracking Mechanisms", "18"),
    ("Table 13: Regularly Scheduled Meetings", "19"),
    ("Table 14: Information To Be Shared Within Our Group", "19"),
    ("Table 15: Information To Be Provided To Other Groups", "20"),
    ("Table 16: Project Deliverables", "20"),
    ("Table 17: System Users and Roles", "21"),
    ("Table 18: Algorithm / Technique Selection", "33"),
    ("Table 19: Performance Comparison of Techniques", "34"),
    ("Table 20: Requirements Traceability Matrix", "36"),
    ("Table 21: Design Deviations", "37"),
    ("Table 22: Implementation Environment", "38"),
    ("Table 23: Demonstration Scenarios", "40"),
    ("Table 24: Test Results Summary", "41")
]
b.append(make_dot_leader_table(lot_items))
b.append(PageBreak())

# LIST OF FIGURES (Own Page, vii, Centered Bold & Underlined, Explicit Figure Numbers)
b.append(Paragraph("<b><u>LIST OF FIGURES</u></b>", style_h1))
b.append(Spacer(1, 8))
lof_items = [
    ("Figure 1: Root Cause Analysis: Comparative Radiographic Profiles across CXRs", "6"),
    ("Figure 2: Proposed Methodology: Multi-Stage Diagnostic Pipeline", "11"),
    ("Figure 3: Project Timeline (Gantt Chart): 12-Week Agile Iteration Schedule", "14"),
    ("Figure 4: Architecture Diagram: Multi-Tier Screening Framework", "22"),
    ("Figure 5: Use Case Diagram: Actor Interactions across Radiologists and Physicians", "23"),
    ("Figure 6: System Class Diagram: Object-Oriented Architecture", "24"),
    ("Figure 7: Main System Activity Workflow: Sequential Data Processing", "25"),
    ("Figure 8: Sequence Diagram: Diagnostic Inference and PDF Export Flow", "26"),
    ("Figure 9: System Data Architecture: In-Memory Dataflow Pipeline", "27"),
    ("Figure 10: UI – Saliency Heatmap and Grad-CAM Localization", "29"),
    ("Figure 11: UI – Sidebar Diagnostic Settings and Benchmark Metrics", "29"),
    ("Figure 12: Module 1: Patient Treatment Protocol – Output", "39"),
    ("Figure 13: Module 2: CURB-65 Severity Calculator – Output", "40")
]
b.append(make_dot_leader_table(lof_items))
b.append(PageBreak())

# LIST OF ABBREVIATIONS (Own Page, viii, Centered Bold & Underlined)
b.append(Paragraph("<b><u>LIST OF ABBREVIATIONS</u></b>", style_h1))
b.append(Spacer(1, 8))
abbr_headers = ["Abbreviation", "Explanation of the Abbreviation"]
abbr_rows = [
    ["AI", "Artificial Intelligence"],
    ["AMTS", "Abbreviated Mental Test Score"],
    ["AP", "Anteroposterior (Radiographic Projection)"],
    ["ATS", "American Thoracic Society"],
    ["AUC", "Area Under the Curve"],
    ["BTS", "British Thoracic Society"],
    ["BUN", "Blood Urea Nitrogen"],
    ["CAD", "Computer-Aided Diagnosis"],
    ["CNN", "Convolutional Neural Network"],
    ["CURB-65", "Confusion, Urea, Respiratory rate, Blood pressure, Age ≥ 65 Severity Score"],
    ["CXR", "Chest X-Ray"],
    ["DenseNet", "Densely Connected Convolutional Network"],
    ["DICOM", "Digital Imaging and Communications in Medicine"],
    ["EMR", "Electronic Medical Record"],
    ["FRC", "Functional Residual Capacity"],
    ["GAP", "Global Average Pooling"],
    ["GPU", "Graphics Processing Unit"],
    ["Grad-CAM", "Gradient-weighted Class Activation Mapping"],
    ["ICU", "Intensive Care Unit"],
    ["MRN", "Medical Record Number"],
    ["PA", "Posteroanterior (Radiographic Projection)"],
    ["ReLU", "Rectified Linear Unit"],
    ["ROC", "Receiver Operating Characteristic"],
    ["SpO2", "Peripheral Capillary Oxygen Saturation"],
    ["UI", "User Interface"],
    ["URTI", "Upper Respiratory Tract Infection"],
    ["XAI", "Explainable Artificial Intelligence"]
]
tbl(abbr_headers, abbr_rows, [2400, 6960])
b.append(PageBreak())

# ABSTRACT (Own Page, ix, Centered Bold & Underlined, Concise ~150-250 Words)
b.append(Paragraph("<b><u>ABSTRACT</u></b>", style_h1))
b.append(Spacer(1, 14))
b.append(Paragraph(
    "Pneumonia remains a leading cause of global pediatric infectious mortality, where clinical triage is frequently hindered by specialist shortages, "
    "diagnostic fatigue, and overlapping anatomical shadows on chest radiographs. To address these limitations, we developed an explainable computer-aided "
    "diagnostic system combining dual deep learning architectures—a fine-tuned DenseNet121 backbone and a custom convolutional neural network—with mathematical "
    "Gradient-weighted Class Activation Mapping (Grad-CAM) and thoracic radiomic opacity indexing. Evaluated on a benchmark cohort of 5,856 pediatric chest radiographs (1,583 Normal, 4,273 Pneumonia), "
    "the proposed DenseNet121 model achieves 93.8% test accuracy, 96.5% sensitivity, and an ROC-AUC of 0.978 with sub-second inference latency. "
    "To bridge machine learning predictions to bedside practice, an interactive clinical dashboard delivers targeted bacterial versus viral treatment protocols, "
    "an automated CURB-65 severity triage calculator, and hospital-ready PDF report generation. This framework provides an interpretable, high-sensitivity diagnostic assistant "
    "for emergency triage and resource-constrained clinics.",
    style_body_first_line
))
b.append(Spacer(1, 14))
b.append(Paragraph("<b>Keywords: Pneumonia Detection, Deep Learning, DenseNet121, Explainable AI, Grad-CAM, CURB-65 Severity Triage.</b>", style_body))
b.append(PageBreak())

# =========================================================================
# BODY CHAPTERS 1 TO 14 (Adapted from build_full_document_content.py)
# =========================================================================
with open(os.path.join(BASE_DIR, "scripts/build_full_document_content.py"), "r", encoding="utf-8") as f_code:
    lines = f_code.readlines()

# Execute body building calls dynamically
start_idx = 0
end_idx = len(lines)
for idx, line in enumerate(lines):
    if "# CHAPTER 1: INTRODUCTION" in line:
        start_idx = idx
    if "b.append(p(ref, space_after=100))" in line:
        end_idx = idx + 1

body_script = "".join(lines[start_idx:end_idx])
exec(body_script)

# Filter story to keep only valid flowables
story = []
for item in b:
    if isinstance(item, (Paragraph, Spacer, RLImage, Table, PageBreak, KeepTogether, HRFlowable)):
        story.append(item)

print(f"Total Flowables assembled: {len(story)}")
print("Compiling PDF document with ReportLab...")

doc = SimpleDocTemplate(
    OUTPUT_PDF,
    pagesize=letter,
    leftMargin=54,
    rightMargin=54,
    topMargin=54,
    bottomMargin=54
)

doc.build(story, canvasmaker=NumberedCanvas)
print(f"SUCCESS: Generated PDF at {OUTPUT_PDF}")
print(f"File size: {os.path.getsize(OUTPUT_PDF)} bytes")

# Copy to brain artifact directory as well
import shutil
shutil.copyfile(OUTPUT_PDF, BRAIN_PDF)
print(f"Copied to brain directory at {BRAIN_PDF}")
