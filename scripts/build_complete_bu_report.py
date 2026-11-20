#!/usr/bin/env python3
"""
Complete Builder for Bennett University SCSET Miniproject Report
Project Title: Pneumonia Detection from Chest X-ray Images Using Deep Learning
Team 25: Aman Raj (E23CSEU0928), Raaghav Sharma (E23CSEU0914)
Mentor: Sarthak Mishra | Dean: Dr. Abhay Bansal
"""

import os
import zipfile
import shutil
import xml.sax.saxutils as saxutils

TEMPLATE_DOCX = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/.user_uploaded/media_1795192042396_561f3c4a.docx"
OUTPUT_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports"
OUTPUT_DOCX = os.path.join(OUTPUT_DIR, "Bennett_University_Team25_Pneumonia_Detection_Project_Report.docx")
FIGURES_DIR = os.path.join(OUTPUT_DIR, "figures")
TEMP_DIR = os.path.join(OUTPUT_DIR, "temp_docx_build")

def escape(text):
    return saxutils.escape(str(text))

def p(text, style=None, bold=False, italic=False, align=None, page_break_before=False, space_after=120):
    pPr = []
    if style: pPr.append(f'<w:pStyle w:val="{style}"/>')
    if align: pPr.append(f'<w:jc w:val="{align}"/>')
    if page_break_before: pPr.append('<w:pageBreakBefore/>')
    if space_after: pPr.append(f'<w:spacing w:after="{space_after}"/>')
    pPr_xml = f'<w:pPr>{"".join(pPr)}</w:pPr>' if pPr else ''
    
    rPr = []
    if bold: rPr.append('<w:b/>')
    if italic: rPr.append('<w:i/>')
    rPr_xml = f'<w:rPr>{"".join(rPr)}</w:rPr>' if rPr else ''
    return f'<w:p>{pPr_xml}<w:r>{rPr_xml}<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'

def h(level, text, page_break=False):
    style = f"Heading{level}" if isinstance(level, int) else level
    return p(text, style=style, page_break_before=page_break, space_after=140)

def bullet(text):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/>'
        f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
        f'<w:spacing w:after="80"/></w:pPr>'
        f'<w:r><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'
    )

def tbl(headers, rows, col_widths=None):
    total_w = 9360
    n_cols = len(headers)
    if not col_widths:
        w_per_col = total_w // n_cols
        col_widths = [w_per_col] * n_cols
    
    tbl_xml = [
        '<w:tbl>',
        '<w:tblPr>',
        f'<w:tblW w:w="{total_w}" w:type="dxa"/>',
        '<w:tblBorders>',
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>',
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>',
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>',
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>',
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>',
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>',
        '</w:tblBorders>',
        '<w:tblCellMar><w:left w:w="120" w:type="dxa"/><w:right w:w="120" w:type="dxa"/><w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/></w:tblCellMar>',
        '</w:tblPr>'
    ]
    
    # Header row
    tbl_xml.append('<w:tr>')
    for h_text, cw in zip(headers, col_widths):
        tbl_xml.append(
            f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="1E3A8A"/></w:tcPr>'
            f'<w:p><w:pPr><w:pStyle w:val="TableText"/><w:jc w:val="center"/><w:spacing w:after="40"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/></w:rPr><w:t>{escape(h_text)}</w:t></w:r></w:p></w:tc>'
        )
    tbl_xml.append('</w:tr>')
    
    # Data rows
    for r_idx, row in enumerate(rows):
        shd = 'F8FAFC' if r_idx % 2 == 1 else 'FFFFFF'
        tbl_xml.append('<w:tr>')
        for c_idx, (cell, cw) in enumerate(zip(row, col_widths)):
            align = "left" if c_idx > 0 else "center"
            tbl_xml.append(
                f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{shd}"/></w:tcPr>'
                f'<w:p><w:pPr><w:pStyle w:val="TableText"/><w:jc w:val="{align}"/><w:spacing w:after="40"/></w:pPr>'
                f'<w:r><w:t xml:space="preserve">{escape(cell)}</w:t></w:r></w:p></w:tc>'
            )
        tbl_xml.append('</w:tr>')
    
    tbl_xml.append('</w:tbl>')
    return "".join(tbl_xml)

def cap(label, num, title):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="Caption"/><w:jc w:val="center"/><w:spacing w:before="100" w:after="160"/></w:pPr>'
        f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{escape(label)} </w:t></w:r>'
        f'<w:fldSimple w:instr="SEQ {label} \\* ARABIC"><w:r><w:rPr><w:b/></w:rPr><w:t>{num}</w:t></w:r></w:fldSimple>'
        f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">: {escape(title)}</w:t></w:r></w:p>'
    )

def img_drawing(rId, cx, cy, doc_id, name, descr):
    return (
        f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="80"/></w:pPr>'
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:effectExtent l="0" t="0" r="0" b="0"/>'
        f'<wp:docPr id="{doc_id}" name="{escape(name)}" descr="{escape(descr)}"/>'
        f'<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name=""/><pic:cNvPicPr><a:picLocks noChangeAspect="1" noChangeArrowheads="1"/></pic:cNvPicPr></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rId}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr bwMode="auto"><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
    )

def code_box(lines):
    total_w = 9360
    rows_xml = []
    for line in lines:
        rows_xml.append(
            f'<w:p><w:pPr><w:spacing w:after="20"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="18"/></w:rPr>'
            f'<w:t xml:space="preserve">{escape(line)}</w:t></w:r></w:p>'
        )
    return (
        f'<w:tbl><w:tblPr><w:tblW w:w="{total_w}" w:type="dxa"/>'
        f'<w:tblBorders>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="2563EB"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        f'<w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        f'</w:tblBorders>'
        f'<w:tblCellMar><w:top w:w="120" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/>'
        f'<w:left w:w="160" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tblCellMar>'
        f'</w:tblPr>'
        f'<w:tr><w:tc><w:tcPr><w:tcW w:w="{total_w}" w:type="dxa"/>'
        f'<w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/></w:tcPr>'
        f'{"".join(rows_xml)}'
        f'</w:tc></w:tr></w:tbl>'
    )

def diagram_box(lines):
    return code_box(lines)

print("Starting document assembly script...")
