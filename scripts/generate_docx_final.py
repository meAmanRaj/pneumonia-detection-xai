#!/usr/bin/env python3
"""
Updated OpenXML Document Primitives adhering 100% to Bennett University SCSET Template alignments.
"""

import os
import zipfile
import shutil
import xml.sax.saxutils as saxutils

def esc(text):
    return saxutils.escape(str(text))

def p(text, style=None, bold=False, italic=False, underline=False, align=None, page_break_before=False, space_after=120, space_before=0, first_line_indent=0, left_indent=0, size=None):
    pPr = []
    if style:
        pPr.append(f'<w:pStyle w:val="{style}"/>')
    if page_break_before:
        pPr.append('<w:pageBreakBefore/>')
    if first_line_indent > 0:
        pPr.append(f'<w:ind w:firstLine="{first_line_indent}"/>')
    elif left_indent > 0:
        pPr.append(f'<w:ind w:left="{left_indent}"/>')
    
    spacing_attrs = []
    if space_before > 0:
        spacing_attrs.append(f'w:before="{space_before}"')
    if space_after >= 0:
        spacing_attrs.append(f'w:after="{space_after}"')
    if spacing_attrs:
        pPr.append(f'<w:spacing {" ".join(spacing_attrs)}/>')
        
    # Determine exact alignment as per Bennett University SCSET template:
    if align is None:
        if style in ["FrontHeading", "Heading1", "Heading2", "Heading3", "Caption"]:
            align = "center"
        else:
            align = "both"  # Default body paragraphs are justified
            
    pPr.append(f'<w:jc w:val="{align}"/>')
        
    pPr_xml = f'<w:pPr>{"".join(pPr)}</w:pPr>' if pPr else ''
    
    rPr = []
    if bold:
        rPr.append('<w:b/><w:bCs/>')
    if italic:
        rPr.append('<w:i/><w:iCs/>')
    if underline:
        rPr.append('<w:u w:val="single"/>')
    if size:
        rPr.append(f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>')
    rPr_xml = f'<w:rPr>{"".join(rPr)}</w:rPr>' if rPr else ''
    
    return f'<w:p>{pPr_xml}<w:r>{rPr_xml}<w:t xml:space="preserve">{esc(text)}</w:t></w:r></w:p>'

def h(level, text, page_break=False):
    style = f"Heading{level}" if isinstance(level, int) else level
    # Chapter headings and subheadings are center-aligned, bold, and underlined as per template specifications
    align = "center"
    underline = True if style in ["Heading1", "Heading2"] else False
    bold = True
    space_b = 320 if style in ["Heading1", "FrontHeading"] else (240 if style == "Heading2" else 180)
    space_a = 160 if style in ["Heading1", "FrontHeading"] else (120 if style == "Heading2" else 100)
    return p(text, style=style, bold=bold, underline=underline, page_break_before=page_break, space_before=space_b, space_after=space_a, align=align)

def toc_entry(title, page, level=1):
    style = f"TOC{level}"
    return (
        f'<w:p><w:pPr><w:pStyle w:val="{style}"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs></w:pPr>'
        f'<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>'
        f'<w:r><w:tab/></w:r>'
        f'<w:r><w:t>{esc(page)}</w:t></w:r>'
        f'</w:p>'
    )

def lot_entry(title, page):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="TableofFigures"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs></w:pPr>'
        f'<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>'
        f'<w:r><w:tab/></w:r>'
        f'<w:r><w:t>{esc(page)}</w:t></w:r>'
        f'</w:p>'
    )

def lof_entry(title, page):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="TableofFigures"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs></w:pPr>'
        f'<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>'
        f'<w:r><w:tab/></w:r>'
        f'<w:r><w:t>{esc(page)}</w:t></w:r>'
        f'</w:p>'
    )

def bullet(text):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/>'
        f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
        f'<w:spacing w:after="80"/><w:jc w:val="both"/></w:pPr>'
        f'<w:r><w:t xml:space="preserve">{esc(text)}</w:t></w:r></w:p>'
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
        '<w:jc w:val="center"/>', # Centered table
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
            f'<w:r><w:rPr><w:b/><w:bCs/><w:color w:val="FFFFFF"/></w:rPr><w:t>{esc(h_text)}</w:t></w:r></w:p></w:tc>'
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
                f'<w:r><w:t xml:space="preserve">{esc(cell)}</w:t></w:r></w:p></w:tc>'
            )
        tbl_xml.append('</w:tr>')
    
    tbl_xml.append('</w:tbl>')
    return "".join(tbl_xml)

def cap(label, num, title):
    # Caption inherits center alignment from styles.xml
    return (
        f'<w:p><w:pPr><w:pStyle w:val="Caption"/><w:jc w:val="center"/><w:spacing w:before="120" w:after="160"/></w:pPr>'
        f'<w:r><w:rPr><w:b/><w:bCs/></w:rPr><w:t xml:space="preserve">{esc(label)} </w:t></w:r>'
        f'<w:fldSimple w:instr="SEQ {label} \\* ARABIC"><w:r><w:rPr><w:b/><w:bCs/></w:rPr><w:t>{num}</w:t></w:r></w:fldSimple>'
        f'<w:r><w:rPr><w:b/><w:bCs/></w:rPr><w:t xml:space="preserve">: {esc(title)}</w:t></w:r></w:p>'
    )

def img_drawing(rId, cx, cy, doc_id, name, descr):
    return (
        f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="140" w:after="80"/></w:pPr>'
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:effectExtent l="0" t="0" r="0" b="0"/>'
        f'<wp:docPr id="{doc_id}" name="{esc(name)}" descr="{esc(descr)}"/>'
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
            f'<w:p><w:pPr><w:spacing w:after="20"/><w:jc w:val="left"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="18"/></w:rPr>'
            f'<w:t xml:space="preserve">{esc(line)}</w:t></w:r></w:p>'
        )
    return (
        f'<w:tbl><w:tblPr><w:tblW w:w="{total_w}" w:type="dxa"/>'
        f'<w:jc w:val="center"/>'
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
