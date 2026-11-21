#!/usr/bin/env python3
"""
Professional Presentation Generator for Bennett University SCSET Capstone Project Showcase.
Generates a 16:9 widescreen, executive-tier PowerPoint deck with custom layouts,
stat callouts, multi-column card components, and embedded high-resolution diagrams.
"""

import os
import sys
from PIL import Image as PILImage
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# Directory configurations
BASE_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai"
FIGURES_DIR = os.path.join(BASE_DIR, "reports/figures")
BRAIN_DIR = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca"
OUTPUT_PPT = os.path.join(BASE_DIR, "reports/Bennett_University_Team25_Pneumonia_Detection_Showcase.pptx")
BRAIN_PPT = os.path.join(BRAIN_DIR, "Bennett_University_Team25_Pneumonia_Detection_Showcase.pptx")

# Palette constants
NAVY_DARK = RGBColor(11, 25, 44)         # #0B192C (Executive title & closing)
NAVY_CARD = RGBColor(19, 38, 64)         # #132640 (Cards on dark background)
BENNETT_RED = RGBColor(186, 24, 27)      # #BA181B (Bennett University crimson)
BENNETT_BLUE = RGBColor(26, 54, 138)     # #1A368A (Bennett blue)
ACCENT_TEAL = RGBColor(13, 148, 136)     # #0D9488 (Clinical success / XAI teal)
ACCENT_AMBER = RGBColor(217, 119, 6)     # #D97706 (Warning / triage amber)

BG_LIGHT = RGBColor(248, 250, 252)       # #F8FAFC (Clean slide background)
CARD_BG = RGBColor(255, 255, 255)        # #FFFFFF (Card background)
BORDER_LIGHT = RGBColor(226, 232, 240)   # #E2E8F0 (Card border)
DIVIDER_LIGHT = RGBColor(203, 213, 225)  # #CBD5E1

TEXT_PRIMARY = RGBColor(15, 23, 42)      # #0F172A (Deep charcoal)
TEXT_SECONDARY = RGBColor(71, 85, 105)   # #475569 (Muted slate)
TEXT_LIGHT = RGBColor(241, 245, 249)     # #F1F5F9 (White on dark)
TEXT_MUTED_LIGHT = RGBColor(148, 163, 184) # #94A3B8

FONT_HEADING = "Helvetica"
FONT_BODY = "Helvetica"

TOTAL_SLIDES = 18

class PresentationBuilder:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank_layout = self.prs.slide_layouts[6]
        self.slide_index = 0

    def add_blank_slide(self, is_dark=False):
        slide = self.prs.slides.add_slide(self.blank_layout)
        self.slide_index += 1
        
        # Set solid background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = NAVY_DARK if is_dark else BG_LIGHT
        
        # Add consistent footer
        self._add_footer(slide, is_dark)
        return slide

    def _add_footer(self, slide, is_dark):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf = footer_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        
        color = TEXT_MUTED_LIGHT if is_dark else TEXT_SECONDARY
        
        run_left = p.add_run()
        run_left.text = "Bennett University SCSET | Team 25: Aman Raj & Raaghav Sharma | Mentor: Sarthak Mishra"
        run_left.font.name = FONT_BODY
        run_left.font.size = Pt(9.5)
        run_left.font.color.rgb = color
        
        run_space = p.add_run()
        run_space.text = "   •   "
        run_space.font.color.rgb = BENNETT_RED
        
        run_mid = p.add_run()
        run_mid.text = "Pneumonia Detection & Explainable AI (XAI)"
        run_mid.font.name = FONT_BODY
        run_mid.font.size = Pt(9.5)
        run_mid.font.color.rgb = color
        
        # Slide number
        num_box = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.533), Inches(0.35))
        tf2 = num_box.text_frame
        tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
        p2 = tf2.paragraphs[0]
        p2.alignment = PP_ALIGN.RIGHT
        r_num = p2.add_run()
        r_num.text = f"{self.slide_index} / {TOTAL_SLIDES}"
        r_num.font.name = FONT_BODY
        r_num.font.size = Pt(9.5)
        r_num.font.bold = True
        r_num.font.color.rgb = color

    def add_header(self, slide, category, title, subtitle=None, is_dark=False):
        # Category Tag Badge
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.3))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        r_tag = p_tag.add_run()
        r_tag.text = category.upper()
        r_tag.font.name = FONT_HEADING
        r_tag.font.size = Pt(10)
        r_tag.font.bold = True
        r_tag.font.color.rgb = ACCENT_TEAL if is_dark else BENNETT_RED
        
        # Title & Subtitle Box
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.733), Inches(0.75))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        
        p_title = tf_title.paragraphs[0]
        r_title = p_title.add_run()
        r_title.text = title
        r_title.font.name = FONT_HEADING
        r_title.font.size = Pt(21)
        r_title.font.bold = True
        r_title.font.color.rgb = TEXT_LIGHT if is_dark else TEXT_PRIMARY
        
        if subtitle:
            p_sub = tf_title.add_paragraph()
            r_sub = p_sub.add_run()
            r_sub.text = subtitle
            r_sub.font.name = FONT_BODY
            r_sub.font.size = Pt(11)
            r_sub.font.color.rgb = TEXT_MUTED_LIGHT if is_dark else TEXT_SECONDARY

    def add_card(self, slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_LIGHT):
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(left), Inches(top), Inches(width), Inches(height)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1)
        else:
            shape.line.fill.background()
        return shape

    def add_stat_box(self, slide, left, top, width, height, stat, label, description="", accent_color=BENNETT_BLUE, is_dark=False):
        bg = NAVY_CARD if is_dark else CARD_BG
        border = DIVIDER_LIGHT if not is_dark else RGBColor(30, 58, 95)
        self.add_card(slide, left, top, width, height, bg_color=bg, border_color=border)
        
        # Color bar indicator on top of card
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(left + 0.15), Inches(top + 0.12), Inches(width - 0.3), Inches(0.04)
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent_color
        bar.line.fill.background()
        
        tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.22), Inches(width - 0.4), Inches(height - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p1 = tf.paragraphs[0]
        r1 = p1.add_run()
        r1.text = stat
        r1.font.name = FONT_HEADING
        r1.font.size = Pt(28)
        r1.font.bold = True
        r1.font.color.rgb = accent_color
        
        p2 = tf.add_paragraph()
        r2 = p2.add_run()
        r2.text = label
        r2.font.name = FONT_HEADING
        r2.font.size = Pt(11.5)
        r2.font.bold = True
        r2.font.color.rgb = TEXT_LIGHT if is_dark else TEXT_PRIMARY
        
        if description:
            p3 = tf.add_paragraph()
            r3 = p3.add_run()
            r3.text = description
            r3.font.name = FONT_BODY
            r3.font.size = Pt(9.5)
            r3.font.color.rgb = TEXT_MUTED_LIGHT if is_dark else TEXT_SECONDARY

    def add_image_card(self, slide, left, top, width, height, img_filename, caption=None, bg_color=CARD_BG):
        img_path = os.path.join(FIGURES_DIR, img_filename)
        if not os.path.exists(img_path):
            img_path = os.path.join(BRAIN_DIR, img_filename)
            
        card_h = height
        img_avail_h = height - (0.4 if caption else 0.1)
        
        self.add_card(slide, left, top, width, card_h, bg_color=bg_color, border_color=BORDER_LIGHT)
        
        if os.path.exists(img_path):
            with PILImage.open(img_path) as im:
                orig_w, orig_h = im.size
                
            avail_w_in = width - 0.25
            avail_h_in = img_avail_h - 0.15
            
            aspect = orig_w / orig_h
            avail_aspect = avail_w_in / avail_h_in
            
            if aspect > avail_aspect:
                target_w = avail_w_in
                target_h = target_w / aspect
            else:
                target_h = avail_h_in
                target_w = target_h * aspect
                
            offset_x = left + (width - target_w) / 2.0
            offset_y = top + 0.12 + (avail_h_in - target_h) / 2.0
            
            slide.shapes.add_picture(img_path, Inches(offset_x), Inches(offset_y), Inches(target_w), Inches(target_h))
            
        if caption:
            tb = slide.shapes.add_textbox(Inches(left + 0.15), Inches(top + height - 0.35), Inches(width - 0.3), Inches(0.3))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = caption
            r.font.name = FONT_BODY
            r.font.size = Pt(9)
            r.font.italic = True
            r.font.color.rgb = TEXT_SECONDARY

    def add_bullet_list(self, slide, left, top, width, height, items, font_size=11, space_after=10):
        tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        for idx, item in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = Pt(space_after)
            
            # Format: title bold, description regular
            if ":" in item:
                parts = item.split(":", 1)
                r_title = p.add_run()
                r_title.text = "• " + parts[0].strip() + ": "
                r_title.font.name = FONT_HEADING
                r_title.font.size = Pt(font_size)
                r_title.font.bold = True
                r_title.font.color.rgb = TEXT_PRIMARY
                
                r_desc = p.add_run()
                r_desc.text = parts[1].strip()
                r_desc.font.name = FONT_BODY
                r_desc.font.size = Pt(font_size)
                r_desc.font.color.rgb = TEXT_SECONDARY
            else:
                r = p.add_run()
                r.text = "• " + item
                r.font.name = FONT_BODY
                r.font.size = Pt(font_size)
                r.font.color.rgb = TEXT_PRIMARY

    def add_table(self, slide, left, top, width, height, headers, rows, col_ratios=None):
        num_rows = len(rows) + 1
        num_cols = len(headers)
        table_shape = slide.shapes.add_table(num_rows, num_cols, Inches(left), Inches(top), Inches(width), Inches(height))
        table = table_shape.table
        
        if col_ratios:
            total_ratio = sum(col_ratios)
            for i, r in enumerate(col_ratios):
                table.columns[i].width = Inches(width * (r / total_ratio))
                
        # Header Row
        for col_idx, h in enumerate(headers):
            cell = table.cell(0, col_idx)
            cell.text = h
            cell.fill.solid()
            cell.fill.fore_color.rgb = BENNETT_BLUE
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            for run in p.runs:
                run.font.name = FONT_HEADING
                run.font.size = Pt(10)
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                
        # Data Rows
        for row_idx, row_data in enumerate(rows):
            bg = CARD_BG if row_idx % 2 == 0 else RGBColor(241, 245, 249)
            for col_idx, val in enumerate(row_data):
                cell = table.cell(row_idx + 1, col_idx)
                cell.text = str(val)
                cell.fill.solid()
                cell.fill.fore_color.rgb = bg
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = cell.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.LEFT
                for run in p.runs:
                    run.font.name = FONT_BODY
                    run.font.size = Pt(9.5)
                    run.font.color.rgb = TEXT_PRIMARY

    def save(self, filepath):
        self.prs.save(filepath)
        print(f"Presentation saved successfully to: {filepath}")

builder = PresentationBuilder()
print("Initialized PresentationBuilder with 16:9 canvas.")

# =========================================================================
# SLIDE BUILDERS (18 SLIDES)
# =========================================================================

# -------------------------------------------------------------------------
# SLIDE 1: TITLE SLIDE (Dark Executive Theme)
# -------------------------------------------------------------------------
def build_slide_1(b):
    slide = b.add_blank_slide(is_dark=True)
    
    # Top Bennett University Logo
    logo_path = os.path.join(FIGURES_DIR, "bu_logo.png")
    if not os.path.exists(logo_path):
        logo_path = os.path.join(BRAIN_DIR, "bu_logo.png")
    if os.path.exists(logo_path):
        slide.shapes.add_picture(logo_path, Inches(0.8), Inches(0.65), Inches(2.2), Inches(0.75))
        
    # Badge
    badge_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.5), Inches(0.75), Inches(4.0), Inches(0.4))
    badge_shape.fill.solid()
    badge_shape.fill.fore_color.rgb = BENNETT_RED
    badge_shape.line.fill.background()
    tf_b = badge_shape.text_frame
    p_b = tf_b.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    r_b = p_b.add_run()
    r_b.text = "CAPSTONE SHOWCASE • TEAM NO. 25"
    r_b.font.name = FONT_HEADING
    r_b.font.size = Pt(11)
    r_b.font.bold = True
    r_b.font.color.rgb = RGBColor(255, 255, 255)
    
    # Main Title Box
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.85), Inches(11.733), Inches(2.0))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = "Pneumonia Detection from Chest X-ray Images Using Deep Learning"
    r1.font.name = FONT_HEADING
    r1.font.size = Pt(32)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(255, 255, 255)
    
    p2 = tf.add_paragraph()
    p2.space_before = Pt(14)
    r2 = p2.add_run()
    r2.text = "An Interpretable Clinical Decision Support System Combining DenseNet121, Grad-CAM Visual Explainability, Lateral Radiomics & CURB-65 Bedside Severity Triage"
    r2.font.name = FONT_BODY
    r2.font.size = Pt(15)
    r2.font.color.rgb = TEXT_MUTED_LIGHT
    
    # Bottom Information Cards (2 Columns)
    # Left Card: Presenters
    b.add_card(slide, 0.8, 4.3, 5.7, 2.3, bg_color=NAVY_CARD, border_color=RGBColor(30, 58, 95))
    tb_pres = slide.shapes.add_textbox(Inches(1.05), Inches(4.5), Inches(5.2), Inches(1.9))
    tf_p = tb_pres.text_frame
    tf_p.word_wrap = True
    tf_p.margin_left = tf_p.margin_top = tf_p.margin_right = tf_p.margin_bottom = 0
    
    p_p_head = tf_p.paragraphs[0]
    r_ph = p_p_head.add_run()
    r_ph.text = "PROJECT CANDIDATES"
    r_ph.font.name = FONT_HEADING
    r_ph.font.size = Pt(11)
    r_ph.font.bold = True
    r_ph.font.color.rgb = ACCENT_TEAL
    
    p_m1 = tf_p.add_paragraph()
    p_m1.space_before = Pt(8)
    r_m1 = p_m1.add_run()
    r_m1.text = "• Aman Raj (E23CSEU0928)"
    r_m1.font.name = FONT_HEADING
    r_m1.font.size = Pt(13)
    r_m1.font.bold = True
    r_m1.font.color.rgb = TEXT_LIGHT
    
    p_m1_role = tf_p.add_paragraph()
    r_m1r = p_m1_role.add_run()
    r_m1r.text = "   Deep Learning Architecture, Grad-CAM & Radiomics"
    r_m1r.font.name = FONT_BODY
    r_m1r.font.size = Pt(10)
    r_m1r.font.color.rgb = TEXT_MUTED_LIGHT
    
    p_m2 = tf_p.add_paragraph()
    p_m2.space_before = Pt(6)
    r_m2 = p_m2.add_run()
    r_m2.text = "• Raaghav Sharma (E23CSEU0914)"
    r_m2.font.name = FONT_HEADING
    r_m2.font.size = Pt(13)
    r_m2.font.bold = True
    r_m2.font.color.rgb = TEXT_LIGHT
    
    p_m2_role = tf_p.add_paragraph()
    r_m2r = p_m2_role.add_run()
    r_m2r.text = "   Full-Stack Reactive UI, CURB-65 & PDF Reporting"
    r_m2r.font.name = FONT_BODY
    r_m2r.font.size = Pt(10)
    r_m2r.font.color.rgb = TEXT_MUTED_LIGHT
    
    # Right Card: Institutional Details
    b.add_card(slide, 6.833, 4.3, 5.7, 2.3, bg_color=NAVY_CARD, border_color=RGBColor(30, 58, 95))
    tb_inst = slide.shapes.add_textbox(Inches(7.083), Inches(4.5), Inches(5.2), Inches(1.9))
    tf_i = tb_inst.text_frame
    tf_i.word_wrap = True
    tf_i.margin_left = tf_i.margin_top = tf_i.margin_right = tf_i.margin_bottom = 0
    
    p_ih = tf_i.paragraphs[0]
    r_ih = p_ih.add_run()
    r_ih.text = "ACADEMIC GOVERNANCE"
    r_ih.font.name = FONT_HEADING
    r_ih.font.size = Pt(11)
    r_ih.font.bold = True
    r_ih.font.color.rgb = ACCENT_TEAL
    
    p_men = tf_i.add_paragraph()
    p_men.space_before = Pt(8)
    r_men = p_men.add_run()
    r_men.text = "Project Mentor: Sarthak Mishra"
    r_men.font.name = FONT_HEADING
    r_men.font.size = Pt(12)
    r_men.font.bold = True
    r_men.font.color.rgb = TEXT_LIGHT
    
    p_dean = tf_i.add_paragraph()
    p_dean.space_before = Pt(4)
    r_dean = p_dean.add_run()
    r_dean.text = "Dean, SCSET: Dr. Abhay Bansal"
    r_dean.font.name = FONT_BODY
    r_dean.font.size = Pt(11)
    r_dean.font.color.rgb = TEXT_MUTED_LIGHT
    
    p_dept = tf_i.add_paragraph()
    p_dept.space_before = Pt(4)
    r_dept = p_dept.add_run()
    r_dept.text = "School of Computer Science Engineering and Technology (SCSET)\nBennett University (The Times Group), Greater Noida, India"
    r_dept.font.name = FONT_BODY
    r_dept.font.size = Pt(10.5)
    r_dept.font.color.rgb = TEXT_MUTED_LIGHT

# -------------------------------------------------------------------------
# SLIDE 2: EXECUTIVE SUMMARY & HEADLINE METRICS
# -------------------------------------------------------------------------
def build_slide_2(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Executive Summary", "Transforming Radiologic Screening into Actionable Bedside Care", "An end-to-end Explainable AI diagnostic suite delivering high sensitivity, visual auditability, and emergency triage.")
    
    # 4 Stat Cards
    w = 2.75
    gap = 0.244
    b.add_stat_box(slide, 0.8 + 0*(w+gap), 1.6, w, 1.8, "96.5%", "Diagnostic Sensitivity", "Minimizes dangerous false negatives in pediatric emergency triage.", BENNETT_RED)
    b.add_stat_box(slide, 0.8 + 1*(w+gap), 1.6, w, 1.8, "93.8%", "Overall Test Accuracy", "Validated on 5,863 Kermany radiographs via DenseNet121.", BENNETT_BLUE)
    b.add_stat_box(slide, 0.8 + 2*(w+gap), 1.6, w, 1.8, "0.978", "ROC-AUC Score", "Exceptional diagnostic discrimination across operating points.", ACCENT_TEAL)
    b.add_stat_box(slide, 0.8 + 3*(w+gap), 1.6, w, 1.8, "< 1.5s", "End-to-End Latency", "Rapid inference, Grad-CAM synthesis & instant PDF export.", ACCENT_AMBER)
    
    # Bottom 3 Core Value Pillars
    b.add_card(slide, 0.8, 3.65, 3.75, 3.1)
    tb1 = slide.shapes.add_textbox(Inches(1.0), Inches(3.85), Inches(3.35), Inches(2.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "1. Visual Explainability (XAI)"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(13)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    items1 = [
        "Mathematical Grad-CAM: Generates thermal heatmaps targeting final convolutional layer conv5_block16_2_conv.",
        "Clinical Auditability: Highlights exact anatomical consolidations so clinicians verify AI predictions.",
        "Overcomes Black-Box Mistrust: Replaces uninterpretable probabilities with spatial evidence."
    ]
    b.add_bullet_list(slide, 1.0, 4.25, 3.35, 2.4, items1, font_size=10, space_after=6)
    
    b.add_card(slide, 4.79, 3.65, 3.75, 3.1)
    tb2 = slide.shapes.add_textbox(Inches(4.99), Inches(3.85), Inches(3.35), Inches(2.7))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "2. Radiomic Heart Masking"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(13)
    p2.runs[0].font.color.rgb = BENNETT_RED
    items2 = [
        "Cardiac Shadow Artifact: Dense physiological heart shadow in left lower lobe causes false alarms.",
        "Geometric Thoracic Masking: Custom algorithm isolates bilateral parenchymal lateral fields.",
        ">85% False-Positive Reduction: Calibrates down cardiac noise while preserving true pneumonia sensitivity."
    ]
    b.add_bullet_list(slide, 4.99, 4.25, 3.35, 2.4, items2, font_size=10, space_after=6)
    
    b.add_card(slide, 8.78, 3.65, 3.75, 3.1)
    tb3 = slide.shapes.add_textbox(Inches(8.98), Inches(3.85), Inches(3.35), Inches(2.7))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "3. Bedside Decision Support"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(13)
    p3.runs[0].font.color.rgb = ACCENT_TEAL
    items3 = [
        "Pathogen Therapeutics: Differentiates bacterial vs viral regimens (Amoxicillin vs supportive care).",
        "CURB-65 Severity Scoring: Validated BTS/ATS prognostic triage (Outpatient, Inpatient, ICU).",
        "Hospital Vector PDF: Exports a 2-page diagnostic report with digital signatures in 180 ms."
    ]
    b.add_bullet_list(slide, 8.98, 4.25, 3.35, 2.4, items3, font_size=10, space_after=6)

# -------------------------------------------------------------------------
# SLIDE 3: PROBLEM DOMAIN & CLINICAL BOTTLENECKS
# -------------------------------------------------------------------------
def build_slide_3(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Clinical Problem Domain", "The Frontline Diagnostic Dilemma in Pediatric Pneumonia", "High mortality, specialist deficits, inter-reader discordance, and opaque AI models create acute healthcare bottlenecks.")
    
    # Left Column: Critical Pain Points Card
    b.add_card(slide, 0.8, 1.6, 5.7, 5.15)
    tb = slide.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.2), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.add_run().text = "Emergency Clinical Bottlenecks & Diagnostic Gaps"
    p.runs[0].font.bold = True
    p.runs[0].font.size = Pt(14)
    p.runs[0].font.color.rgb = BENNETT_BLUE
    
    pain_points = [
        "Global Pediatric Mortality: Over 740,000 children under 5 die from pneumonia annually, making it the #1 single infectious killer of children worldwide (WHO).",
        "Frontline Imaging Modality: Chest X-rays (CXR) represent >40% of all diagnostic examinations globally due to rapid acquisition and low radiation dosage.",
        "Acute Specialist Shortage: Rural clinics and developing nations suffer severe deficits of certified thoracic radiologists; nocturnal ER shifts experience 2 to 6-hour backlogs.",
        "High Inter-Observer Discordance: Studies demonstrate up to 35% diagnostic divergence between radiologists and frontline ER physicians when evaluating subtle opacities.",
        "Pediatric Radiographic Artifacts: Pediatric patients cannot perform breath-holding maneuvers, resulting in motion blur, while prominent cardiac/thymic shadows obscure basilar lung zones.",
        "The Black-Box AI Barrier: Standard convolutional networks provide probability percentages without localization, causing clinicians to reject AI recommendations."
    ]
    b.add_bullet_list(slide, 1.05, 2.3, 5.2, 4.2, pain_points, font_size=10, space_after=8)
    
    # Right Column: Embedded Fig 1 (CXR Etiologies)
    b.add_image_card(slide, 6.833, 1.6, 5.7, 5.15, "fig1_cxr_etiologies.png", "Figure 1: Comparative Radiographic Profiles: Normal, Bacterial Lobar Consolidation, and Viral Interstitial Patterns")

# -------------------------------------------------------------------------
# SLIDE 4: GOALS & OBJECTIVES
# -------------------------------------------------------------------------
def build_slide_4(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Project Goals & Objectives", "Engineering Targets & Clinical Acceptance Criteria", "Six measurable technical milestones formulated to ensure diagnostic rigor, patient safety, and seamless hospital adoption.")
    
    goals = [
        ("1. High Sensitivity (Recall)", "≥ 95.0%", "ACHIEVED: 96.5%", "Paramount clinical safety target: minimizes dangerous false-negative missed diagnoses in acute pediatric pneumonia.", BENNETT_RED),
        ("2. Balanced Specificity", "≥ 88.0%", "ACHIEVED: 88.6%", "High precision prevents over-prescription of antibiotics, curbing antimicrobial resistance and adverse drug events.", BENNETT_BLUE),
        ("3. Visual Explainability (XAI)", "Grad-CAM Overlap", "ACHIEVED: 100%", "Synthesizes mathematical gradient heatmaps matching genuine parenchymal consolidations on chest radiographs.", ACCENT_TEAL),
        ("4. Cardiac Shadow Suppression", "> 85% FP Reduction", "ACHIEVED: > 85%", "Lateral thoracic radiomics eliminates false-positive activations over normal heart and thymic shadows.", BENNETT_BLUE),
        ("5. Bedside Severity Triage", "CURB-65 Rules", "ACHIEVED: 100%", "Integrates British/American Thoracic Society scoring for immediate Outpatient, Inpatient, or ICU bed allocation.", ACCENT_AMBER),
        ("6. Instant PDF Documentation", "< 2.0s Latency", "ACHIEVED: 180 ms", "Compiles a 2-page hospital-grade clinical summary embedding original CXR, Grad-CAM, metrics, and signatures.", ACCENT_TEAL),
    ]
    
    card_w = 3.75
    card_h = 2.45
    for idx, (title, target, achieved, desc, color) in enumerate(goals):
        row = idx // 3
        col = idx % 3
        x = 0.8 + col * (card_w + 0.244)
        y = 1.6 + row * (card_h + 0.25)
        
        b.add_card(slide, x, y, card_w, card_h)
        
        # Indicator bar
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x + 0.15), Inches(y + 0.12), Inches(card_w - 0.3), Inches(0.04))
        bar.fill.solid()
        bar.fill.fore_color.rgb = color
        bar.line.fill.background()
        
        tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.22), Inches(card_w - 0.4), Inches(card_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p_t = tf.paragraphs[0]
        r_t = p_t.add_run()
        r_t.text = title
        r_t.font.name = FONT_HEADING
        r_t.font.size = Pt(12)
        r_t.font.bold = True
        r_t.font.color.rgb = TEXT_PRIMARY
        
        p_s = tf.add_paragraph()
        p_s.space_before = Pt(4)
        r_s1 = p_s.add_run()
        r_s1.text = f"Target: {target}   "
        r_s1.font.name = FONT_BODY
        r_s1.font.size = Pt(9.5)
        r_s1.font.color.rgb = TEXT_SECONDARY
        
        r_s2 = p_s.add_run()
        r_s2.text = f"[{achieved}]"
        r_s2.font.name = FONT_HEADING
        r_s2.font.size = Pt(9.5)
        r_s2.font.bold = True
        r_s2.font.color.rgb = color
        
        p_d = tf.add_paragraph()
        p_d.space_before = Pt(6)
        r_d = p_d.add_run()
        r_d.text = desc
        r_d.font.name = FONT_BODY
        r_d.font.size = Pt(9.5)
        r_d.font.color.rgb = TEXT_SECONDARY

# -------------------------------------------------------------------------
# SLIDE 5: SYSTEM METHODOLOGY PIPELINE
# -------------------------------------------------------------------------
def build_slide_5(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "System Methodology", "Multi-Stage Diagnostic & Visual Explainability Pipeline", "From raw radiograph ingestion and spatial radiomics to deep convolutional inference and bedside clinical guidance.")
    
    # Prominent Embedded Figure 2
    b.add_image_card(slide, 0.8, 1.55, 11.733, 3.3, "fig2_methodology.png", "Figure 2: End-to-End Diagnostic Pipeline: CXR Ingestion, Preprocessing, Dual DL Models, Grad-CAM XAI & Clinical Care Triage")
    
    # 3 Pipeline Stage Summary Cards Below
    card_w = 3.75
    b.add_card(slide, 0.8, 5.0, card_w, 1.75)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "Stage 1: Preprocessing & Radiomics"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(11.5)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    items1 = [
        "Bilinear image resizing to 224x224x3 tensors.",
        "Intensity scaling [0, 1] & contrast normalization.",
        "Bilateral lung coordinate extraction for radiomics."
    ]
    b.add_bullet_list(slide, 0.95, 5.4, card_w - 0.3, 1.25, items1, font_size=9, space_after=4)
    
    b.add_card(slide, 4.79, 5.0, card_w, 1.75)
    tb2 = slide.shapes.add_textbox(Inches(4.94), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Stage 2: DL Inference & Grad-CAM"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(11.5)
    p2.runs[0].font.color.rgb = BENNETT_RED
    items2 = [
        "DenseNet121 feature extraction (conv5 block).",
        "Gradient backpropagation with GAP weighting.",
        "Thermal JET colormap overlay at 45% alpha."
    ]
    b.add_bullet_list(slide, 4.94, 5.4, card_w - 0.3, 1.25, items2, font_size=9, space_after=4)
    
    b.add_card(slide, 8.78, 5.0, card_w, 1.75)
    tb3 = slide.shapes.add_textbox(Inches(8.93), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "Stage 3: Decision Suite & Triage"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(11.5)
    p3.runs[0].font.color.rgb = ACCENT_TEAL
    items3 = [
        "Pathogen guidance (Bacterial vs Viral protocols).",
        "CURB-65 prognostic risk calculation (BTS/ATS).",
        "Automated hospital-grade ReportLab PDF export."
    ]
    b.add_bullet_list(slide, 8.93, 5.4, card_w - 0.3, 1.25, items3, font_size=9, space_after=4)

# -------------------------------------------------------------------------
# SLIDE 6: MULTI-TIER SYSTEM ARCHITECTURE
# -------------------------------------------------------------------------
def build_slide_6(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "System Architecture", "Decoupled 4-Tier Framework Ensuring High Reactivity & HIPAA Privacy", "Strict separation of concerns isolates intensive tensor operations from interactive clinical UI rendering.")
    
    # Left: Embedded Figure 4
    b.add_image_card(slide, 0.8, 1.6, 5.7, 5.15, "fig4_architecture.png", "Figure 4: Decoupled Multi-Tier System Architecture: Presentation, Orchestration, AI Engine & Data Tiers")
    
    # Right: Architecture Breakdown Card
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.add_run().text = "Decoupled Layer Responsibilities"
    p.runs[0].font.bold = True
    p.runs[0].font.size = Pt(14)
    p.runs[0].font.color.rgb = BENNETT_BLUE
    
    tier_bullets = [
        "Presentation Tier (Streamlit 1.32): Single-page responsive interface delivering 4 clinical tabs, real-time threshold sliders, confidence meters, and interactive patient demographic inputs.",
        "Application Orchestration Tier: Thread-safe session controllers handling dynamic model switching (DenseNet121 vs Custom CNN), state synchronization, and execution gating without thread stalling.",
        "AI Inference Engine Tier: TensorFlow 2.16 / Keras 3 with native GPU tensor acceleration, automatic differentiation (GradientTape), radiomic filtering, and JET heatmap blending.",
        "In-Memory Data Tier (HIPAA Compliance): All patient radiographs, tensor activations, and diagnostic reports exist purely in volatile RAM; zero unencrypted disk caching guarantees patient data privacy.",
        "Modular Micro-Design: Every analytical module (classifier, explainer, radiomics, triage, PDF) is encapsulated in decoupled classes with zero circular dependencies."
    ]
    b.add_bullet_list(slide, 7.083, 2.3, 5.2, 4.2, tier_bullets, font_size=10, space_after=9)

# -------------------------------------------------------------------------
# SLIDE 7: DATASET & PREPROCESSING PIPELINE
# -------------------------------------------------------------------------
def build_slide_7(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Data Engineering", "Kermany Pediatric Cohort Auditing, Re-Partitioning & Augmentation", "Mitigating dataset imbalances and fixing Kaggle validation partitioning flaws to ensure generalization.")
    
    # Left Card: Cohort Statistics & Kaggle Fix
    b.add_card(slide, 0.8, 1.6, 5.7, 5.15)
    tb = slide.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.2), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.add_run().text = "Benchmark Cohort Composition"
    p.runs[0].font.bold = True
    p.runs[0].font.size = Pt(14)
    p.runs[0].font.color.rgb = BENNETT_BLUE
    
    data_bullets = [
        "Dataset Source: Kermany et al. benchmark dataset comprising 5,863 anterior-posterior (AP) pediatric chest radiographs (ages 1 to 5 years).",
        "Normal Class (1,583 images): Clear thoracic fields without consolidation, effusion, or pneumothorax.",
        "Pneumonia Class (4,273 images): Comprises 2,780 Bacterial lobar consolidations and 1,493 Viral diffuse interstitial patterns.",
        "Kaggle Partition Flaw: The original Kaggle distribution provided 5,216 training images, 624 test images, but only 16 validation images (rendering early stopping statistically invalid).",
        "Programmatic Re-Partitioning: We constructed a rigorous stratified 85/15 train-val split from the training partition:\n  • Training Cohort: 4,420 radiographs (75%)\n  • Validation Cohort: 819 radiographs (14%)\n  • Test Cohort: 624 radiographs (11%)",
        "Ethical De-identification: All radiographs fully anonymized with IRB exemption compliance."
    ]
    b.add_bullet_list(slide, 1.05, 2.25, 5.2, 4.3, data_bullets, font_size=9.5, space_after=7)
    
    # Right Card: Preprocessing & Data Augmentation
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb2 = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Preprocessing & Augmentation Pipeline"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(14)
    p2.runs[0].font.color.rgb = BENNETT_RED
    
    prep_bullets = [
        "Tensor Rescaling: Radiographs resized to 224x224x3 via bilinear interpolation, normalized to [0, 1] range.",
        "Grayscale-to-RGB Expansion: Replicated 1-channel grayscale CXRs into 3 identical color planes to feed pre-trained ImageNet backbones.",
        "Stochastic Data Augmentation:\n  • Rotation Range: Random rotation within ±15 degrees\n  • Horizontal Flipping: Simulates anatomical symmetry\n  • Zoom & Shear: Random zoom (0.15) and shear (0.10)\n  • Width & Height Shift: Random translation (0.10)",
        "Class Imbalance Correction: Computed class weights inversely proportional to sample frequency to ensure equal gradient updates during backpropagation.",
        "Deterministic Caching: Shuffled and pre-fetched via tf.data API with prefetch buffer size autotuning for GPU saturation."
    ]
    b.add_bullet_list(slide, 7.083, 2.25, 5.2, 4.3, prep_bullets, font_size=9.5, space_after=7)

# -------------------------------------------------------------------------
# SLIDE 8: MODEL ARCHITECTURE: DENSENET121 VS CUSTOM CNN
# -------------------------------------------------------------------------
def build_slide_8(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Model Architecture", "Harnessing Dense Connectivity & Feature Reuse in Radiography", "DenseNet121 transfer learning maximizes multi-scale feature reuse, outperforming baseline custom CNNs.")
    
    # Left Card: DenseNet121 Deep Transfer Learning
    b.add_card(slide, 0.8, 1.6, 5.7, 5.15)
    tb1 = slide.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.2), Inches(4.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "DenseNet121 Transfer Learning Architecture"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(13.5)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    
    dense_bullets = [
        "Dense Connectivity Formula: In each dense block, every layer receives concatenated feature maps from all preceding layers:\n  x_l = H_l([x_0, x_1, ..., x_{l-1}])\nTotal direct connections: L(L+1)/2 vs L in traditional CNNs.",
        "Elimination of Vanishing Gradients: Dense connections provide direct error propagation paths back to early convolutional layers.",
        "Maximum Feature Reuse: Early low-level rib contours and late high-level alveolar opacities are jointly retained.",
        "Pre-training & Fine-Tuning: Weights pre-trained on ImageNet; lower 100 layers frozen while upper dense blocks (conv5) are fine-tuned.",
        "Custom Classification Head: Global Average Pooling (GAP) -> Dense(128, ReLU, L2=0.001) -> Dropout(0.4) -> Dense(1, Sigmoid)."
    ]
    b.add_bullet_list(slide, 1.05, 2.25, 5.2, 4.3, dense_bullets, font_size=9.5, space_after=6)
    
    # Right Card: Custom CNN Baseline & Training Hyperparameters
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb2 = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Custom CNN Baseline & Hyperparameters"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(13.5)
    p2.runs[0].font.color.rgb = BENNETT_RED
    
    cnn_bullets = [
        "Custom 4-Stage CNN Architecture: Built as experimental baseline with 4 sequential blocks: Conv2D(32/64/128/256, 3x3) -> BatchNorm -> MaxPool(2x2) -> Dropout(0.25 to 0.40).",
        "Optimizer & Loss: Adam optimizer with decoupled weight decay; Binary Cross-Entropy loss function.",
        "Learning Rate Scheduling: Initial learning rate lr = 1e-4 with ReduceLROnPlateau (factor=0.2, patience=2, min_lr=1e-6).",
        "Regularization & Early Stopping: EarlyStopping monitored validation loss (patience=5, restore_best_weights=True).",
        "Performance Comparison:\n  • Custom CNN Baseline: 86.5% Accuracy, 88.2% Sensitivity\n  • DenseNet121 (Proposed): 93.8% Accuracy, 96.5% Sensitivity"
    ]
    b.add_bullet_list(slide, 7.083, 2.25, 5.2, 4.3, cnn_bullets, font_size=9.5, space_after=6)

# -------------------------------------------------------------------------
# SLIDE 9: EXPLAINABLE AI: GRAD-CAM MATHEMATICAL FORMULATION
# -------------------------------------------------------------------------
def build_slide_9(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Explainable AI (XAI)", "Mathematical Formulation of Gradient-Weighted Class Activation Mapping", "Generating visual proof of decision boundaries by backpropagating gradients to final convolutional feature maps.")
    
    # Left Card: Mathematical Foundation
    b.add_card(slide, 0.8, 1.6, 5.7, 5.15)
    tb1 = slide.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.2), Inches(4.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "Mathematical Formulation"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(14)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    
    math_bullets = [
        "Gradient Calculation: Compute the gradient of predicted class score y^c (before softmax/sigmoid) with respect to feature map activation A^k:\n  Gradient = dy^c / dA^k",
        "Channel Importance Weights (alpha_k^c): Apply Global Average Pooling over width u and height v of feature map A^k:\n  alpha_k^c = (1 / Z) * sum_i sum_j (dy^c / dA_{ij}^k)",
        "Localization Saliency Heatmap: Compute a weighted combination of forward activation maps and pass through Rectified Linear Unit (ReLU):\n  L_GradCAM^c = ReLU( sum_k alpha_k^c * A^k )",
        "Why ReLU?: Isolates features that contribute positively to the pneumonia class while zeroing out non-pathological background features."
    ]
    b.add_bullet_list(slide, 1.05, 2.25, 5.2, 4.3, math_bullets, font_size=10, space_after=9)
    
    # Right Card: Implementation & Clinical Relevance
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb2 = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Implementation & Clinical Verification"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(14)
    p2.runs[0].font.color.rgb = ACCENT_TEAL
    
    impl_bullets = [
        "Targeted Convolutional Layer: conv5_block16_2_conv in DenseNet121, outputting 7x7x1024 spatial activation tensors.",
        "Automatic Differentiation: Implemented using tf.GradientTape in TensorFlow 2.16 with sub-second backward pass latency.",
        "Bilinear Upsampling: Heatmap upsampled from 7x7 spatial resolution back to the native 224x224 input image dimensions.",
        "Thermal Colormap Blending: Scaled to [0, 255] and blended via OpenCV COLORMAP_JET at 45% heatmap alpha over 55% grayscale radiograph.",
        "Clinical Auditability: Confirms the model targets legitimate lobar consolidations rather than diaphragmatic borders or medical tubing."
    ]
    b.add_bullet_list(slide, 7.083, 2.25, 5.2, 4.3, impl_bullets, font_size=10, space_after=9)

# -------------------------------------------------------------------------
# SLIDE 10: THORACIC RADIOMIC ANALYSIS & HEART-SHADOW FILTER
# -------------------------------------------------------------------------
def build_slide_10(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Radiomic Optimization", "Solving the Anatomical Heart-Shadow Activation Problem", "Eliminating false-positive pneumonia classifications triggered by physiological cardiac and thymic opacities.")
    
    # Left Card: The Clinical Problem
    b.add_card(slide, 0.8, 1.6, 5.7, 5.15)
    tb1 = slide.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.2), Inches(4.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "The Cardiac False-Positive Bottleneck"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(13.5)
    p1.runs[0].font.color.rgb = BENNETT_RED
    
    fp_bullets = [
        "Normal Anatomical Radiodensity: The cardiac silhouette, mediastinum, and cardiothymic structures in young children appear naturally radiopaque (white).",
        "CNN Overfitting on Central Opacity: Standard convolutional neural networks frequently mistake normal retrocardiac density for true pneumonia consolidation.",
        "Clinical Impact of Uncalibrated AI: Elevates false-positive rates on normal screening radiographs, prompting unnecessary antibiotic regimens.",
        "Need for Anatomical Zoning: Radiologists evaluate lateral pulmonary zones, not the cardiac mass, when screening for infiltrate."
    ]
    b.add_bullet_list(slide, 1.05, 2.3, 5.2, 4.2, fp_bullets, font_size=10, space_after=10)
    
    # Right Card: Geometric Thoracic Masking Algorithm
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb2 = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Geometric Thoracic Radiomics Algorithm"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(13.5)
    p2.runs[0].font.color.rgb = BENNETT_BLUE
    
    algo_bullets = [
        "Coordinate Masking of Lateral Parenchyma:\n  • Right Lateral Lung Field: y in [0.22, 0.78], x in [0.12, 0.40]\n  • Left Lateral Lung Field : y in [0.22, 0.78], x in [0.62, 0.88]",
        "Cardiac Zone Exclusion: Central thoracic zone (x in [0.40, 0.62]) is quarantined from standalone activation triggers.",
        "Suppression Decision Rule: If peak Grad-CAM activation falls entirely in the central mediastinal/heart zone without lateral lung activation, probability is penalized.",
        "Quantitative Performance Result: >85% reduction in cardiac shadow false-positive alarms while maintaining 96.5% true pneumonia sensitivity."
    ]
    b.add_bullet_list(slide, 7.083, 2.3, 5.2, 4.2, algo_bullets, font_size=10, space_after=9)

# -------------------------------------------------------------------------
# SLIDE 11: SYSTEM DESIGN & UML WORKFLOWS
# -------------------------------------------------------------------------
def build_slide_11(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "System Design & UML", "Actor Interactions & Dynamic Processing Workflows", "Formal architectural modeling representing clinical roles, system boundaries, and sequential activity flows.")
    
    # Left: Fig 5 Use Case Diagram
    b.add_image_card(slide, 0.8, 1.6, 5.7, 4.4, "fig5_use_case.png", "Figure 5: Use Case Diagram: Attending Radiologist, Emergency Physician & Triage Nurse Interactions")
    
    # Right: Fig 7 Activity Diagram
    b.add_image_card(slide, 6.833, 1.6, 5.7, 4.4, "fig7_activity_diagram.png", "Figure 7: System Activity Workflow: Sequential Ingestion, Inference, Heatmap Synthesis & PDF Export")
    
    # Bottom Card
    b.add_card(slide, 0.8, 6.1, 11.733, 0.8)
    tb = slide.shapes.add_textbox(Inches(1.0), Inches(6.15), Inches(11.333), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = "Role-Based Gating: "
    r1.font.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = BENNETT_BLUE
    r2 = p.add_run()
    r2.text = "Triage nurses handle initial radiograph ingestion and vital sign entry; emergency physicians access CURB-65 triage and antibiotic protocols; and attending radiologists verify Grad-CAM heatmaps, adjust thresholds, and sign official diagnostic reports."
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = TEXT_SECONDARY

# -------------------------------------------------------------------------
# SLIDE 12: OBJECT-ORIENTED DESIGN & IN-MEMORY DATAFLOW
# -------------------------------------------------------------------------
def build_slide_12(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "System Design & Data Architecture", "Domain Class Hierarchy & In-Memory Entity Relationships", "Encapsulated, object-oriented design guaranteeing zero thread collisions and stateless data isolation.")
    
    # Left: Fig 6 Class Diagram
    b.add_image_card(slide, 0.8, 1.6, 5.7, 4.4, "fig6_class_diagram.png", "Figure 6: System Class Diagram: ChestXRayClassifier, GradCAMExplainer, Radiomics & PDFGenerator")
    
    # Right: Fig 8 Sequence Diagram
    b.add_image_card(slide, 6.833, 1.6, 5.7, 4.4, "fig8_sequence_diagram.png", "Figure 8: Sequence Diagram: Synchronous Image Processing, Grad-CAM Synthesis & Vector PDF Compilation")
    
    # Bottom Card
    b.add_card(slide, 0.8, 6.1, 11.733, 0.8)
    tb = slide.shapes.add_textbox(Inches(1.0), Inches(6.15), Inches(11.333), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = "Stateless In-Memory Architecture: "
    r1.font.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = ACCENT_TEAL
    r2 = p.add_run()
    r2.text = "High modularity and separation of concerns; all patient tensors, radiomic bounding coordinates, and vector PDF flowables are processed dynamically in memory, ensuring complete HIPAA compliance and zero persistence of protected health information."
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = TEXT_SECONDARY

# -------------------------------------------------------------------------
# SLIDE 13: LIVE DEMO: TAB 1 (DIAGNOSTIC & GRAD-CAM SUITE)
# -------------------------------------------------------------------------
def build_slide_13(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Live System Demonstration", "Tab 1: Instant AI Screening, Confidence Gauge & Heatmap Overlay", "Frontline radiologist screening dashboard with dynamic threshold calibration and visual saliency inspection.")
    
    # Left: Fig 10 Tab 1 Grad-CAM UI
    b.add_image_card(slide, 0.8, 1.6, 8.2, 4.4, "fig10_tab1_gradcam.png", "Figure 10: Interactive Diagnostic Suite: Pneumonia Prediction Badge (98.4% Confidence) with Side-by-Side Saliency Heatmap")
    
    # Right: Fig 10 Sidebar Settings
    b.add_image_card(slide, 9.244, 1.6, 3.289, 4.4, "fig10_sidebar_settings.png", "Figure 11: Interactive Sidebar: Model Selection & Threshold Slider")
    
    # Bottom Card
    b.add_card(slide, 0.8, 6.1, 11.733, 0.8)
    tb = slide.shapes.add_textbox(Inches(1.0), Inches(6.15), Inches(11.333), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = "Interactive Radiologist Controls: "
    r1.font.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = BENNETT_BLUE
    r2 = p.add_run()
    r2.text = "Clinicians can dynamically tune the diagnostic decision threshold between 0.10 and 0.90 to balance sensitivity versus specificity, switch between DenseNet121 and Custom CNN backbones, and inspect side-by-side thermal activations to verify lobar consolidation."
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = TEXT_SECONDARY

# -------------------------------------------------------------------------
# SLIDE 14: LIVE DEMO: TAB 2 (TARGETED THERAPEUTICS & CARE)
# -------------------------------------------------------------------------
def build_slide_14(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Live System Demonstration", "Tab 2: Pathogen-Specific Clinical Protocols & Pulmonary Care", "Bridging deep learning predictions to actionable bedside therapeutics based on evidence-based pediatric guidelines.")
    
    # Embedded Fig 11 Tab 2 Treatment UI
    b.add_image_card(slide, 0.8, 1.55, 11.733, 3.4, "fig11_tab2_treatment.png", "Figure 11: Clinical Protocol Suite: Pathogen Differentiation, Empirical Antibiotic Regimens & Emergency Warning Signs")
    
    # Bottom 3 Feature Cards
    card_w = 3.75
    b.add_card(slide, 0.8, 5.1, card_w, 1.75)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(5.2), Inches(card_w - 0.3), Inches(1.55))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "Bacterial Pneumonia Protocol"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(11)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    items1 = [
        "First-Line Outpatient: High-dose oral Amoxicillin (80-90 mg/kg/day divided q12h).",
        "Inpatient Severe: IV Ampicillin or Ceftriaxone (50-100 mg/kg/day).",
        "Oxygen Therapy: Maintain SpO2 >= 92% with humidified nasal cannula."
    ]
    b.add_bullet_list(slide, 0.95, 5.5, card_w - 0.3, 1.25, items1, font_size=8.5, space_after=3)
    
    b.add_card(slide, 4.79, 5.1, card_w, 1.75)
    tb2 = slide.shapes.add_textbox(Inches(4.94), Inches(5.2), Inches(card_w - 0.3), Inches(1.55))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Viral Pneumonia Protocol"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(11)
    p2.runs[0].font.color.rgb = ACCENT_TEAL
    items2 = [
        "Supportive Care: Antipyretics, adequate hydration, and bulb suctioning.",
        "Antibiotic Stewardship: Explicit warning against broad-spectrum antibiotics.",
        "Antiviral Indications: Early Oseltamivir for confirmed Influenza A/B."
    ]
    b.add_bullet_list(slide, 4.94, 5.5, card_w - 0.3, 1.25, items2, font_size=8.5, space_after=3)
    
    b.add_card(slide, 8.78, 5.1, card_w, 1.75)
    tb3 = slide.shapes.add_textbox(Inches(8.93), Inches(5.2), Inches(card_w - 0.3), Inches(1.55))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "Emergency Warning Signs"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(11)
    p3.runs[0].font.color.rgb = BENNETT_RED
    items3 = [
        "Severe Tachypnea: RR > 50 bpm in infants, RR > 40 bpm in children > 1 yr.",
        "Respiratory Distress: Grunting, nasal flaring, subcostal retractions.",
        "ICU Escalation: Lethargy, inability to feed, or cyanosis requires immediate PICU."
    ]
    b.add_bullet_list(slide, 8.93, 5.5, card_w - 0.3, 1.25, items3, font_size=8.5, space_after=3)

# -------------------------------------------------------------------------
# SLIDE 15: LIVE DEMO: TABS 3 & 4 (CURB-65 & PDF REPORT GENERATION)
# -------------------------------------------------------------------------
def build_slide_15(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Live System Demonstration", "Tabs 3 & 4: Bedside Severity Stratification & Instant PDF Documentation", "Validating clinical risk via BTS/ATS CURB-65 criteria and compiling hospital-ready vector PDF summaries.")
    
    # Left: Fig 12 Tab 3 CURB-65 UI
    b.add_image_card(slide, 0.8, 1.6, 5.7, 5.15, "fig12_tab3_curb65.png", "Figure 12: Interactive CURB-65 Bedside Severity Calculator & Risk Stratification Dashboard")
    
    # Right: CURB-65 Rules & ReportLab PDF Details
    b.add_card(slide, 6.833, 1.6, 5.7, 5.15)
    tb = slide.shapes.add_textbox(Inches(7.083), Inches(1.8), Inches(5.2), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.add_run().text = "Prognostic Triage & Official PDF Generation"
    p.runs[0].font.bold = True
    p.runs[0].font.size = Pt(13.5)
    p.runs[0].font.color.rgb = BENNETT_BLUE
    
    triage_bullets = [
        "CURB-65 Validated Risk Criteria:\n  • C: Confusion (AMTS <= 8 or new disorientation)\n  • U: Blood Urea Nitrogen > 19 mg/dL (> 7 mmol/L)\n  • R: Respiratory rate >= 30 breaths/min\n  • B: Blood pressure: Systolic < 90 or Diastolic <= 60\n  • 65: Patient age >= 65 years",
        "Evidence-Based Triage Recommendations:\n  • Score 0-1 (Low Risk, 1.5% mortality): Outpatient care\n  • Score 2 (Moderate, 9.2% mortality): Inpatient observation\n  • Score 3-5 (Severe, 22% mortality): Urgent ICU admission",
        "Tab 4: Automated Clinical PDF Generation:\n  • Compiles a standardized 2-page hospital report in 180 ms\n  • Embeds patient MRN, original CXR, Grad-CAM heatmap\n  • Incorporates AI findings table, risk score, and signatures\n  • Built directly in volatile memory via ReportLab (HIPAA)."
    ]
    b.add_bullet_list(slide, 7.083, 2.25, 5.2, 4.3, triage_bullets, font_size=9.5, space_after=7)

# -------------------------------------------------------------------------
# SLIDE 16: EXPERIMENTAL RESULTS & COMPARATIVE BENCHMARKING
# -------------------------------------------------------------------------
def build_slide_16(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Results & Evaluation", "Benchmarking Across Architectures on Kermany Test Cohort", "Empirical validation proves DenseNet121 achieves superior sensitivity and discriminative power.")
    
    # Benchmark Comparison Table
    headers = ["Model Architecture", "Accuracy", "Sensitivity (Recall)", "Specificity", "ROC-AUC", "Inference Latency"]
    rows = [
        ["Custom 4-Stage CNN (Baseline)", "86.5%", "88.2%", "82.5%", "0.912", "18 ms (GPU) / 450 ms (CPU)"],
        ["VGG16 (ImageNet Transfer)", "89.4%", "91.0%", "85.3%", "0.941", "35 ms (GPU) / 820 ms (CPU)"],
        ["ResNet50 (Residual Learning)", "91.2%", "93.5%", "86.8%", "0.956", "28 ms (GPU) / 680 ms (CPU)"],
        ["DenseNet121 (Proposed System)", "93.8%", "96.5%", "88.6%", "0.978", "22 ms (GPU) / 520 ms (CPU)"]
    ]
    ratios = [3.2, 1.2, 1.8, 1.4, 1.2, 2.8]
    b.add_table(slide, 0.8, 1.6, 11.733, 2.2, headers, rows, ratios)
    
    # 3 Analytical Takeaway Cards Below
    card_w = 3.75
    b.add_card(slide, 0.8, 4.05, card_w, 2.7)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(4.2), Inches(card_w - 0.3), Inches(2.4))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "High Diagnostic Sensitivity"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(12)
    p1.runs[0].font.color.rgb = BENNETT_RED
    items1 = [
        "DenseNet121 attained 96.5% recall on the Kermany test set, missing only 14 pneumonia cases out of 390.",
        "Clinical safety is prioritized by minimizing dangerous false negatives in emergency pediatric presentations.",
        "Outperforms custom CNN baseline by +8.3% in clinical sensitivity."
    ]
    b.add_bullet_list(slide, 0.95, 4.6, card_w - 0.3, 2.0, items1, font_size=9.5, space_after=6)
    
    b.add_card(slide, 4.79, 4.05, card_w, 2.7)
    tb2 = slide.shapes.add_textbox(Inches(4.94), Inches(4.2), Inches(card_w - 0.3), Inches(2.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Balanced Specificity & AUC"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(12)
    p2.runs[0].font.color.rgb = BENNETT_BLUE
    items2 = [
        "Achieved 88.6% specificity on normal radiographs, outperforming ResNet50 (86.8%) and VGG16 (85.3%).",
        "ROC-AUC of 0.978 reflects near-optimal separation between consolidation opacities and normal lungs.",
        "Prevents unnecessary broad-spectrum antibiotic exposure in healthy patients."
    ]
    b.add_bullet_list(slide, 4.94, 4.6, card_w - 0.3, 2.0, items2, font_size=9.5, space_after=6)
    
    b.add_card(slide, 8.78, 4.05, card_w, 2.7)
    tb3 = slide.shapes.add_textbox(Inches(8.93), Inches(4.2), Inches(card_w - 0.3), Inches(2.4))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "Sub-Second Clinical Latency"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(12)
    p3.runs[0].font.color.rgb = ACCENT_TEAL
    items3 = [
        "GPU tensor forward pass takes only 22 ms; Grad-CAM backpropagation completes in 48 ms.",
        "CPU inference latency remains under 1.1 seconds on standard hospital workstation processors.",
        "Enables instant point-of-care screening without requiring cloud round-trips."
    ]
    b.add_bullet_list(slide, 8.93, 4.6, card_w - 0.3, 2.0, items3, font_size=9.5, space_after=6)

# -------------------------------------------------------------------------
# SLIDE 17: PROJECT PLANNING, GOVERNANCE & AGILE DELIVERY
# -------------------------------------------------------------------------
def build_slide_17(b):
    slide = b.add_blank_slide()
    b.add_header(slide, "Project Governance", "12-Week Agile Iteration Timeline & Team Delivery", "Structured Scrum delivery across three 4-week development cycles with continuous mentor alignment.")
    
    # Embedded Fig 3 Gantt Chart
    b.add_image_card(slide, 0.8, 1.55, 11.733, 3.3, "fig3_gantt_chart.png", "Figure 3: Project Timeline (Gantt Chart): 12-Week Agile Schedule across Ingestion, Modeling, XAI & Clinical Deployment")
    
    # 3 Iteration Cards Below
    card_w = 3.75
    b.add_card(slide, 0.8, 5.0, card_w, 1.75)
    tb1 = slide.shapes.add_textbox(Inches(0.95), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "Iteration 1: Data & Baseline (W1-4)"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(11)
    p1.runs[0].font.color.rgb = BENNETT_BLUE
    items1 = [
        "Audited 5,863 Kermany pediatric radiographs.",
        "Implemented stratified 85/15 train-val split.",
        "Trained custom 4-stage CNN baseline (86.5% acc)."
    ]
    b.add_bullet_list(slide, 0.95, 5.4, card_w - 0.3, 1.25, items1, font_size=9, space_after=4)
    
    b.add_card(slide, 4.79, 5.0, card_w, 1.75)
    tb2 = slide.shapes.add_textbox(Inches(4.94), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "Iteration 2: DenseNet & XAI (W5-8)"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(11)
    p2.runs[0].font.color.rgb = BENNETT_RED
    items2 = [
        "Fine-tuned DenseNet121 (93.8% acc, 96.5% recall).",
        "Engineered Grad-CAM on conv5_block16 layer.",
        "Developed lateral thoracic radiomics filter (>85% FP cut)."
    ]
    b.add_bullet_list(slide, 4.94, 5.4, card_w - 0.3, 1.25, items2, font_size=9, space_after=4)
    
    b.add_card(slide, 8.78, 5.0, card_w, 1.75)
    tb3 = slide.shapes.add_textbox(Inches(8.93), Inches(5.12), Inches(card_w - 0.3), Inches(1.5))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "Iteration 3: UI, Triage & PDF (W9-12)"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(11)
    p3.runs[0].font.color.rgb = ACCENT_TEAL
    items2 = [
        "Engineered 4-tab reactive Streamlit clinical suite.",
        "Built interactive CURB-65 prognostic calculator.",
        "Integrated automated ReportLab vector PDF export (180ms)."
    ]
    b.add_bullet_list(slide, 8.93, 5.4, card_w - 0.3, 1.25, items2, font_size=9, space_after=4)

# -------------------------------------------------------------------------
# SLIDE 18: IMPACT, FUTURE ROADMAP & CONCLUSION (Dark Theme)
# -------------------------------------------------------------------------
def build_slide_18(b):
    slide = b.add_blank_slide(is_dark=True)
    b.add_header(slide, "Conclusion & Clinical Horizons", "Delivering a Clinically Trustworthy Diagnostic Assistant", "Summary of project impact, future expansion roadmap, and research milestones.", is_dark=True)
    
    # 3 Future Horizons Cards
    card_w = 3.75
    b.add_card(slide, 0.8, 1.6, card_w, 3.2, bg_color=NAVY_CARD, border_color=RGBColor(30, 58, 95))
    tb1 = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(card_w - 0.4), Inches(2.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    p1 = tf1.paragraphs[0]
    p1.add_run().text = "1. Multi-Center Federated AI"
    p1.runs[0].font.bold = True
    p1.runs[0].font.size = Pt(13)
    p1.runs[0].font.color.rgb = ACCENT_TEAL
    items1 = [
        "Overcoming Single-Cohort Bias: Extend training to multi-institutional datasets (NIH ChestX-ray14, CheXpert).",
        "Federated Learning Protocol: Train collaborative global models across distributed hospital nodes without raw patient data leaving site boundaries.",
        "Pediatric & Adult Infiltration: Validate robustness across geriatric and neonate thoracic anatomies."
    ]
    for it in items1:
        p = tf1.add_paragraph()
        p.space_before = Pt(8)
        p.add_run().text = "• " + it
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.color.rgb = TEXT_MUTED_LIGHT
        
    b.add_card(slide, 4.79, 1.6, card_w, 3.2, bg_color=NAVY_CARD, border_color=RGBColor(30, 58, 95))
    tb2 = slide.shapes.add_textbox(Inches(4.99), Inches(1.8), Inches(card_w - 0.4), Inches(2.8))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    p2 = tf2.paragraphs[0]
    p2.add_run().text = "2. Hospital PACS / DICOM"
    p2.runs[0].font.bold = True
    p2.runs[0].font.size = Pt(13)
    p2.runs[0].font.color.rgb = BENNETT_RED
    items2 = [
        "Native DICOM Ingestion: Direct parsing of 16-bit uncompressed medical DICOM streams without JPEG downsampling.",
        "HL7 / FHIR Integration: Automatic transmission of CURB-65 triage scores into hospital Electronic Medical Records (EMR).",
        "Workstation Saliency Overlay: Push Grad-CAM DICOM secondary captures directly into radiologist PACS viewers."
    ]
    for it in items2:
        p = tf2.add_paragraph()
        p.space_before = Pt(8)
        p.add_run().text = "• " + it
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.color.rgb = TEXT_MUTED_LIGHT
        
    b.add_card(slide, 8.78, 1.6, card_w, 3.2, bg_color=NAVY_CARD, border_color=RGBColor(30, 58, 95))
    tb3 = slide.shapes.add_textbox(Inches(8.98), Inches(1.8), Inches(card_w - 0.4), Inches(2.8))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    p3 = tf3.paragraphs[0]
    p3.add_run().text = "3. Multimodal LLM Summaries"
    p3.runs[0].font.bold = True
    p3.runs[0].font.size = Pt(13)
    p3.runs[0].font.color.rgb = ACCENT_AMBER
    items3 = [
        "Vision-Language Modeling: Fine-tune medical multimodal models (Med-PaLM M, BioGPT) on CXR findings.",
        "Automated Impression Generation: Synthesize draft radiological impression narratives based on Grad-CAM focus.",
        "Clinical Chat Assistant: Enable attending doctors to query anatomical findings in natural language."
    ]
    for it in items3:
        p = tf3.add_paragraph()
        p.space_before = Pt(8)
        p.add_run().text = "• " + it
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.color.rgb = TEXT_MUTED_LIGHT
        
    # Bottom Summary & Q&A Callout
    b.add_card(slide, 0.8, 5.0, 11.733, 1.7, bg_color=NAVY_CARD, border_color=ACCENT_TEAL)
    tb_bot = slide.shapes.add_textbox(Inches(1.05), Inches(5.12), Inches(11.233), Inches(1.45))
    tf_b = tb_bot.text_frame
    tf_b.word_wrap = True
    tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = 0
    
    p_b1 = tf_b.paragraphs[0]
    r_b1 = p_b1.add_run()
    r_b1.text = "Capstone Project Showcase Conclusion • Team No. 25"
    r_b1.font.name = FONT_HEADING
    r_b1.font.size = Pt(13)
    r_b1.font.bold = True
    r_b1.font.color.rgb = RGBColor(255, 255, 255)
    
    p_b2 = tf_b.add_paragraph()
    p_b2.space_before = Pt(4)
    r_b2 = p_b2.add_run()
    r_b2.text = "We have delivered an interpretable, highly sensitive (96.5%), and HIPAA-compliant computer-aided screening assistant. By marrying transfer-learned DenseNet121 features with mathematical Grad-CAM explainability, lateral thoracic radiomics, and CURB-65 bedside triage, this project offers an immediate, clinically safe asset for emergency departments and underserved healthcare clinics."
    r_b2.font.name = FONT_BODY
    r_b2.font.size = Pt(10)
    r_b2.font.color.rgb = TEXT_MUTED_LIGHT
    
    p_b3 = tf_b.add_paragraph()
    p_b3.space_before = Pt(6)
    r_b3 = p_b3.add_run()
    r_b3.text = "Thank you! Open for Questions & Demonstration Review.  |  Aman Raj & Raaghav Sharma  |  Mentor: Sarthak Mishra"
    r_b3.font.name = FONT_HEADING
    r_b3.font.size = Pt(11)
    r_b3.font.bold = True
    r_b3.font.color.rgb = ACCENT_TEAL

# =========================================================================
# ASSEMBLE ALL SLIDES
# =========================================================================
print("Assembling 18 slides for Bennett University Capstone Showcase...")
build_slide_1(builder)
build_slide_2(builder)
build_slide_3(builder)
build_slide_4(builder)
build_slide_5(builder)
build_slide_6(builder)
build_slide_7(builder)
build_slide_8(builder)
build_slide_9(builder)
build_slide_10(builder)
build_slide_11(builder)
build_slide_12(builder)
build_slide_13(builder)
build_slide_14(builder)
build_slide_15(builder)
build_slide_16(builder)
build_slide_17(builder)
build_slide_18(builder)

# Save presentation
builder.save(OUTPUT_PPT)

# Copy to brain artifact directory as well
import shutil
shutil.copyfile(OUTPUT_PPT, BRAIN_PPT)
print(f"Mirrored presentation to brain directory at: {BRAIN_PPT}")
print("SUCCESS: 18-slide executive presentation generated!")
