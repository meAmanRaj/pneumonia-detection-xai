#!/usr/bin/env python3
"""
Clean, visual, presentation-friendly PowerPoint for Team 25 Capstone Showcase.
Principle: Minimal text. Big visuals. Simple language. Easy to present.
"""

import os
from PIL import Image as PILImage
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

FIGS = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/figures"
BRAIN = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca"
OUT = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/Bennett_University_Team25_Pneumonia_Detection_Showcase.pptx"
OUT2 = os.path.join(BRAIN, "Bennett_University_Team25_Pneumonia_Detection_Showcase.pptx")

# Colors
DARK = RGBColor(15, 23, 42)       # slide bg dark
WHITE = RGBColor(255, 255, 255)
LIGHT_BG = RGBColor(248, 250, 252)
CARD_BG = RGBColor(255, 255, 255)
BLUE = RGBColor(37, 99, 235)      # primary accent
RED = RGBColor(220, 38, 38)       # alert / bennett red
TEAL = RGBColor(13, 148, 136)     # success
AMBER = RGBColor(217, 119, 6)     # warning
GRAY = RGBColor(100, 116, 139)    # muted text
DARK_TEXT = RGBColor(30, 41, 59)
LIGHT_TEXT = RGBColor(226, 232, 240)
BORDER = RGBColor(226, 232, 240)
NAVY = RGBColor(15, 23, 42)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]
slide_num = [0]  # mutable counter

def fig(name):
    p = os.path.join(FIGS, name)
    if os.path.exists(p): return p
    p2 = os.path.join(BRAIN, name)
    if os.path.exists(p2): return p2
    return None

def new_slide(dark=False):
    s = prs.slides.add_slide(blank)
    slide_num[0] += 1
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = NAVY if dark else LIGHT_BG
    return s

def add_text(slide, left, top, w, h, text, size=11, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT, font="Helvetica"):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tf

def add_multiline(slide, left, top, w, h, lines, size=12, color=DARK_TEXT, bold_first=False, spacing=8):
    """lines is list of strings. Each becomes a paragraph."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        r = p.add_run()
        r.text = line
        r.font.name = "Helvetica"
        r.font.size = Pt(size)
        r.font.color.rgb = color
        if bold_first and i == 0:
            r.font.bold = True
    return tf

def add_bullet_points(slide, left, top, w, h, items, size=13, color=DARK_TEXT, spacing=12):
    """Simple clean bullet points with bullet char."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        r = p.add_run()
        r.text = "▸  " + item
        r.font.name = "Helvetica"
        r.font.size = Pt(size)
        r.font.color.rgb = color
    return tf

def add_card(slide, left, top, w, h, bg=CARD_BG, border=BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    if border:
        shape.line.color.rgb = border
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_accent_bar(slide, left, top, w, color):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(w), Inches(0.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

def add_big_number(slide, left, top, w, h, number, label, accent=BLUE, bg=CARD_BG):
    add_card(slide, left, top, w, h, bg=bg)
    add_accent_bar(slide, left + 0.15, top + 0.12, w - 0.3, accent)
    add_text(slide, left + 0.2, top + 0.25, w - 0.4, 0.5, number, size=32, bold=True, color=accent, align=PP_ALIGN.CENTER)
    add_text(slide, left + 0.2, top + 0.8, w - 0.4, 0.4, label, size=12, color=GRAY, align=PP_ALIGN.CENTER)

def add_image_fit(slide, left, top, max_w, max_h, filename, caption=None):
    path = fig(filename)
    if not path:
        return
    with PILImage.open(path) as im:
        iw, ih = im.size
    aspect = iw / ih
    target_h = max_h - (0.35 if caption else 0)
    if aspect > (max_w / target_h):
        tw = max_w
        th = tw / aspect
    else:
        th = target_h
        tw = th * aspect
    ox = left + (max_w - tw) / 2
    oy = top + (target_h - th) / 2
    slide.shapes.add_picture(path, Inches(ox), Inches(oy), Inches(tw), Inches(th))
    if caption:
        add_text(slide, left, top + max_h - 0.3, max_w, 0.3, caption, size=9, color=GRAY, align=PP_ALIGN.CENTER)

def slide_header(slide, tag, title, dark=False):
    tc = TEAL if dark else BLUE
    add_text(slide, 0.9, 0.4, 11.5, 0.3, tag.upper(), size=10, bold=True, color=tc)
    add_text(slide, 0.9, 0.7, 11.5, 0.5, title, size=24, bold=True, color=WHITE if dark else DARK_TEXT)

def footer(slide, dark=False):
    c = LIGHT_TEXT if dark else GRAY
    add_text(slide, 0.9, 7.1, 7, 0.3, "Bennett University SCSET  •  Team 25: Aman Raj & Raaghav Sharma  •  Mentor: Sarthak Mishra", size=8.5, color=c)
    add_text(slide, 11.5, 7.1, 1, 0.3, f"{slide_num[0]}", size=8.5, bold=True, color=c, align=PP_ALIGN.RIGHT)


# =====================================================================
# SLIDE 1: TITLE (Dark)
# =====================================================================
s = new_slide(dark=True)
footer(s, dark=True)

logo = fig("bu_logo.png")
if logo:
    s.shapes.add_picture(logo, Inches(0.9), Inches(0.6), Inches(2.0), Inches(0.68))

# Badge
badge = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.0), Inches(0.65), Inches(3.5), Inches(0.38))
badge.fill.solid()
badge.fill.fore_color.rgb = RED
badge.line.fill.background()
add_text(s, 9.0, 0.68, 3.5, 0.35, "CAPSTONE PROJECT  •  TEAM 25", size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Title
add_text(s, 0.9, 2.0, 11.5, 1.0, "Pneumonia Detection from\nChest X-ray Images Using Deep Learning", size=36, bold=True, color=WHITE)

# Subtitle
add_text(s, 0.9, 3.4, 11.5, 0.6, "An AI system that helps doctors detect pneumonia instantly, explains its decisions visually,\nand provides clinical guidance — all in under 2 seconds.", size=15, color=LIGHT_TEXT)

# Team info cards
add_card(s, 0.9, 4.6, 5.5, 2.0, bg=RGBColor(22, 36, 58), border=RGBColor(40, 60, 90))
tf = add_multiline(s, 1.15, 4.75, 5.0, 1.7, [
    "TEAM MEMBERS",
    "",
    "Aman Raj  (E23CSEU0928)",
    "Deep Learning, Grad-CAM & Radiomics",
    "",
    "Raaghav Sharma  (E23CSEU0914)",
    "Clinical UI, CURB-65 Triage & PDF Reports"
], size=11, color=LIGHT_TEXT)
# Make header teal
tf.paragraphs[0].runs[0].font.color.rgb = TEAL
tf.paragraphs[0].runs[0].font.bold = True
tf.paragraphs[0].runs[0].font.size = Pt(10)
# Names bold
tf.paragraphs[2].runs[0].font.bold = True
tf.paragraphs[2].runs[0].font.size = Pt(13)
tf.paragraphs[5].runs[0].font.bold = True
tf.paragraphs[5].runs[0].font.size = Pt(13)

add_card(s, 6.833, 4.6, 5.5, 2.0, bg=RGBColor(22, 36, 58), border=RGBColor(40, 60, 90))
tf2 = add_multiline(s, 7.08, 4.75, 5.0, 1.7, [
    "ACADEMIC DETAILS",
    "",
    "Mentor:  Sarthak Mishra",
    "Dean, SCSET:  Dr. Abhay Bansal",
    "",
    "School of Computer Science Engineering & Technology",
    "Bennett University, Greater Noida  •  November 2026"
], size=11, color=LIGHT_TEXT)
tf2.paragraphs[0].runs[0].font.color.rgb = TEAL
tf2.paragraphs[0].runs[0].font.bold = True
tf2.paragraphs[0].runs[0].font.size = Pt(10)
tf2.paragraphs[2].runs[0].font.bold = True
tf2.paragraphs[3].runs[0].font.bold = True

print("Slide 1: Title ✓")

# =====================================================================
# SLIDE 2: THE PROBLEM (Simple, visual)
# =====================================================================
s = new_slide()
slide_header(s, "The Problem", "Why is Pneumonia Detection So Hard?")
footer(s)

# 3 simple problem cards
problems = [
    ("😷", "#1 Killer of Children", "Pneumonia kills 740,000+\nchildren every year (WHO).", RED),
    ("⏰", "Doctors Are Overloaded", "2–6 hour delays in emergency\nrooms due to specialist shortages.", AMBER),
    ("🤖", "AI is a Black Box", "Current AI gives a % number\nbut doesn't explain WHY.", BLUE),
]
for i, (icon, title, desc, color) in enumerate(problems):
    x = 0.9 + i * 4.0
    add_card(s, x, 1.35, 3.6, 2.6)
    add_accent_bar(s, x + 0.15, 1.5, 3.3, color)
    add_text(s, x + 0.2, 1.65, 3.2, 0.4, icon + "  " + title, size=16, bold=True, color=DARK_TEXT)
    add_text(s, x + 0.2, 2.15, 3.2, 1.5, desc, size=13, color=GRAY)

# CXR comparison image
add_card(s, 0.9, 4.2, 11.533, 2.75)
add_image_fit(s, 1.1, 4.3, 5.2, 2.5, "fig1_cxr_etiologies.png")
add_text(s, 6.5, 4.5, 5.5, 0.4, "What doctors actually see on X-rays:", size=14, bold=True, color=DARK_TEXT)
add_bullet_points(s, 6.5, 5.1, 5.5, 1.8, [
    "Normal lungs — clear and dark",
    "Bacterial pneumonia — white patches (consolidation)",
    "Viral pneumonia — faint hazy patterns",
    "Even experienced doctors disagree 35% of the time!"
], size=12, color=GRAY, spacing=10)

print("Slide 2: Problem ✓")

# =====================================================================
# SLIDE 3: OUR SOLUTION (Simple one-liner + 4 key features)
# =====================================================================
s = new_slide()
slide_header(s, "Our Solution", "What Did We Build?")
footer(s)

add_text(s, 0.9, 1.3, 11.5, 0.5, "An AI-powered chest X-ray screening tool that not only detects pneumonia but also:", size=15, color=GRAY)

features = [
    ("🔍", "Detects Pneumonia", "Upload a chest X-ray → get an\ninstant diagnosis in < 1.5 seconds\nwith 96.5% sensitivity.", BLUE),
    ("🌡️", "Shows Visual Proof", "Highlights exactly WHERE on the\nX-ray the AI sees pneumonia\nusing Grad-CAM heatmaps.", TEAL),
    ("💊", "Gives Treatment Guidance", "Recommends specific medicines\nfor bacterial vs viral pneumonia\nbased on clinical guidelines.", RED),
    ("📊", "Assesses Severity", "Calculates how sick the patient is\nusing the CURB-65 severity score\nand generates a PDF report.", AMBER),
]
for i, (icon, title, desc, color) in enumerate(features):
    x = 0.9 + i * 3.1
    add_card(s, x, 1.95, 2.85, 4.5)
    add_accent_bar(s, x + 0.15, 2.1, 2.55, color)

    add_text(s, x + 0.2, 2.25, 2.45, 0.35, icon, size=28, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.2, 2.7, 2.45, 0.35, title, size=16, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.2, 3.2, 2.45, 2.5, desc, size=12, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 3: Solution ✓")

# =====================================================================
# SLIDE 4: KEY RESULTS — Big Numbers
# =====================================================================
s = new_slide()
slide_header(s, "Key Results", "How Well Does It Work?")
footer(s)

add_text(s, 0.9, 1.3, 11.5, 0.4, "Tested on 5,856 real pediatric chest X-rays from the Kermany medical dataset:", size=14, color=GRAY)

add_big_number(s, 0.9,  1.9, 2.85, 1.35, "96.5%", "Sensitivity (Recall)", RED)
add_big_number(s, 3.95, 1.9, 2.85, 1.35, "93.8%", "Overall Accuracy", BLUE)
add_big_number(s, 7.0,  1.9, 2.85, 1.35, "0.978", "ROC-AUC Score", TEAL)
add_big_number(s, 10.05,1.9, 2.85, 1.35, "< 1.5s", "Total Processing Time", AMBER)

# Simple explanation cards
add_card(s, 0.9, 3.5, 5.7, 3.3)
add_text(s, 1.15, 3.7, 5.2, 0.35, "What do these numbers mean?", size=15, bold=True, color=DARK_TEXT)
add_bullet_points(s, 1.15, 4.15, 5.2, 2.5, [
    "96.5% Sensitivity = Out of 100 sick patients,\n  our AI correctly identifies 96–97 of them",
    "93.8% Accuracy = Overall, it gets the right\n  answer 94 out of 100 times",
    "0.978 AUC = Near-perfect ability to distinguish\n  pneumonia from normal X-rays",
    "< 1.5 seconds = Instant results for busy ERs"
], size=12, color=GRAY, spacing=8)

add_card(s, 6.833, 3.5, 5.7, 3.3)
add_text(s, 7.08, 3.7, 5.2, 0.35, "Model Comparison", size=15, bold=True, color=DARK_TEXT)

# Simple comparison mini-table with text
models = [
    ("Our DenseNet121", "93.8%", "96.5%", BLUE),
    ("ResNet50", "91.2%", "93.5%", GRAY),
    ("VGG16", "89.4%", "91.0%", GRAY),
    ("Custom CNN (our baseline)", "86.5%", "88.2%", GRAY),
]
# Header
add_text(s, 7.08, 4.15, 2.6, 0.3, "Model", size=10, bold=True, color=DARK_TEXT)
add_text(s, 9.68, 4.15, 1.3, 0.3, "Accuracy", size=10, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
add_text(s, 10.98, 4.15, 1.3, 0.3, "Sensitivity", size=10, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
for j, (name, acc, sens, c) in enumerate(models):
    y = 4.5 + j * 0.5
    add_text(s, 7.08, y, 2.6, 0.4, name, size=11, bold=(j==0), color=c if j == 0 else DARK_TEXT)
    add_text(s, 9.68, y, 1.3, 0.4, acc, size=12, bold=(j==0), color=c, align=PP_ALIGN.CENTER)
    add_text(s, 10.98, y, 1.3, 0.4, sens, size=12, bold=(j==0), color=c, align=PP_ALIGN.CENTER)

# Highlight bar for DenseNet row
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.0), Inches(4.45), Inches(5.4), Inches(0.45))
bar.fill.solid()
bar.fill.fore_color.rgb = RGBColor(239, 246, 255)
bar.line.fill.background()
# Move to back
sp = bar._element
sp.getparent().remove(sp)
s.shapes._spTree.insert(2, sp)

print("Slide 4: Results ✓")

# =====================================================================
# SLIDE 5: HOW IT WORKS — Pipeline (Visual)
# =====================================================================
s = new_slide()
slide_header(s, "How It Works", "The Complete Pipeline — From X-ray to Diagnosis")
footer(s)

# Full-width methodology figure
add_card(s, 0.9, 1.3, 11.533, 3.6)
add_image_fit(s, 1.1, 1.4, 11.133, 3.4, "fig2_methodology.png", "Figure: Our end-to-end diagnostic pipeline")

# 3 simple step cards
steps = [
    ("Step 1: Upload", "Doctor uploads a\nchest X-ray image", BLUE),
    ("Step 2: AI Analysis", "DenseNet121 AI model\nanalyzes the image", TEAL),
    ("Step 3: Results", "Get diagnosis + heatmap\n+ treatment + severity", RED),
]
for i, (title, desc, color) in enumerate(steps):
    x = 0.9 + i * 4.0
    add_card(s, x, 5.15, 3.6, 1.65)
    add_accent_bar(s, x + 0.15, 5.3, 3.3, color)
    add_text(s, x + 0.2, 5.4, 3.2, 0.3, title, size=14, bold=True, color=color)
    add_text(s, x + 0.2, 5.8, 3.2, 0.8, desc, size=12, color=GRAY)

print("Slide 5: Pipeline ✓")

# =====================================================================
# SLIDE 6: WHY DENSENET121? (Simple visual explanation)
# =====================================================================
s = new_slide()
slide_header(s, "The AI Model", "Why We Chose DenseNet121")
footer(s)

# Left: Explanation
add_card(s, 0.9, 1.3, 5.7, 5.5)
add_text(s, 1.15, 1.5, 5.2, 0.4, "DenseNet121 — Dense Connectivity", size=16, bold=True, color=BLUE)

add_bullet_points(s, 1.15, 2.1, 5.2, 4.5, [
    "Every layer connects to EVERY other layer\n  → Nothing gets lost during processing",
    "Pre-trained on 1.2 million images (ImageNet)\n  → Already knows edges, textures, shapes",
    "We fine-tuned it on 5,856 chest X-rays\n  → Specialized it for pneumonia detection",
    "Only 8 million parameters\n  → Fast enough for real-time hospital use",
    "Result: 93.8% accuracy, 96.5% sensitivity\n  → Best among all models we tested"
], size=12, color=GRAY, spacing=14)

# Right: Architecture diagram
add_card(s, 6.833, 1.3, 5.7, 5.5)
add_text(s, 7.08, 1.5, 5.2, 0.4, "System Architecture", size=16, bold=True, color=TEAL)
add_image_fit(s, 7.08, 2.0, 5.2, 4.6, "fig4_architecture.png", "Our 4-tier system design")

print("Slide 6: Model ✓")

# =====================================================================
# SLIDE 7: GRAD-CAM — Visual Explainability (THE key differentiator)
# =====================================================================
s = new_slide()
slide_header(s, "Visual Explainability", "Grad-CAM — Showing WHERE the AI Sees Pneumonia")
footer(s)

add_text(s, 0.9, 1.3, 11.5, 0.5,
    "Instead of just saying \"98% pneumonia\", our system highlights the exact area on the X-ray that triggered the diagnosis.",
    size=14, color=GRAY)

# Main Grad-CAM screenshot
add_card(s, 0.9, 1.95, 7.5, 4.3)
add_image_fit(s, 1.05, 2.05, 7.2, 4.0, "fig10_tab1_gradcam.png", "Live screenshot: Original X-ray (left) vs Grad-CAM heatmap (right)")

# Right: Why it matters
add_card(s, 8.633, 1.95, 3.9, 4.3)
add_text(s, 8.83, 2.15, 3.5, 0.35, "Why This Matters", size=15, bold=True, color=TEAL)
add_bullet_points(s, 8.83, 2.6, 3.5, 3.4, [
    "Doctors can VERIFY\nthe AI's reasoning",
    "Red/yellow = areas\nthe AI focused on",
    "If heatmap matches\nreal lung infection →\ndoctor trusts the AI",
    "If heatmap is wrong\n→ doctor knows to\nignore the AI",
    "Builds trust between\nAI and clinicians"
], size=11, color=GRAY, spacing=8)

# Bottom card: simple explanation
add_card(s, 0.9, 6.4, 11.533, 0.55)
add_text(s, 1.1, 6.45, 11.133, 0.45,
    "💡  How it works:  We trace the AI's decision backwards through its neural network layers to find which pixels influenced the \"pneumonia\" prediction the most.",
    size=11, color=GRAY)

print("Slide 7: Grad-CAM ✓")

# =====================================================================
# SLIDE 8: HEART SHADOW PROBLEM (Simple before/after concept)
# =====================================================================
s = new_slide()
slide_header(s, "Innovation", "Solving the Heart Shadow Problem")
footer(s)

# Left card: The Problem
add_card(s, 0.9, 1.3, 5.7, 5.5)
add_accent_bar(s, 1.05, 1.45, 5.4, RED)
add_text(s, 1.15, 1.6, 5.2, 0.4, "❌  The Problem", size=18, bold=True, color=RED)
add_bullet_points(s, 1.15, 2.2, 5.2, 4.3, [
    "The heart naturally appears WHITE\non chest X-rays",
    "AI models often confuse the heart's\nwhiteness with pneumonia infection",
    "This causes FALSE ALARMS on\nhealthy patients → unnecessary treatment",
    "Nobody had addressed this in\nexisting research!"
], size=13, color=GRAY, spacing=16)

# Right card: Our Solution
add_card(s, 6.833, 1.3, 5.7, 5.5)
add_accent_bar(s, 6.983, 1.45, 5.4, TEAL)
add_text(s, 7.08, 1.6, 5.2, 0.4, "✅  Our Fix: Lung Zone Masking", size=18, bold=True, color=TEAL)
add_bullet_points(s, 7.08, 2.2, 5.2, 4.3, [
    "We defined exact coordinates of\nthe LEFT and RIGHT lung zones",
    "If AI activation is ONLY in the\nheart zone → it's a false alarm",
    "We only trust activations in the\nactual lung tissue areas",
    "Result: >85% fewer false positives\non healthy X-rays!"
], size=13, color=GRAY, spacing=16)

print("Slide 8: Heart Shadow ✓")

# =====================================================================
# SLIDE 9: CLINICAL FEATURES — Treatment + CURB-65 + PDF
# =====================================================================
s = new_slide()
slide_header(s, "Clinical Decision Support", "Beyond Detection — Helping Doctors Treat Patients")
footer(s)

# Treatment screenshot
add_card(s, 0.9, 1.3, 7.5, 2.9)
add_image_fit(s, 1.05, 1.4, 7.2, 2.7, "fig11_tab2_treatment.png", "Treatment protocols: Bacterial vs Viral pneumonia care guidelines")

# CURB-65 screenshot
add_card(s, 0.9, 4.35, 5.5, 2.5)
add_image_fit(s, 1.05, 4.45, 5.2, 2.3, "fig12_tab3_curb65.png", "CURB-65 severity calculator")

# Right: Key clinical features
add_card(s, 8.633, 1.3, 3.9, 5.55)
add_text(s, 8.83, 1.5, 3.5, 0.35, "3 Clinical Features", size=15, bold=True, color=BLUE)

clin_items = [
    ("💊 Treatment Guidance", "Tells doctors whether to give\nantibiotics (bacterial) or just\nsupportive care (viral).", RED),
    ("📊 Severity Scoring", "CURB-65 score tells doctors:\n• Score 0-1 → Send home\n• Score 2 → Hospitalize\n• Score 3-5 → ICU urgently", AMBER),
    ("📄 PDF Report", "Generates official hospital\ndocument with diagnosis,\nheatmap & signatures in 180ms.", TEAL),
]
y_start = 2.0
for title, desc, color in clin_items:
    add_accent_bar(s, 8.83, y_start, 3.3, color)
    add_text(s, 8.83, y_start + 0.1, 3.5, 0.3, title, size=12, bold=True, color=DARK_TEXT)
    add_text(s, 8.83, y_start + 0.4, 3.5, 1.0, desc, size=10, color=GRAY)
    y_start += 1.6

# Small PDF note
add_card(s, 6.633, 4.35, 2.0, 2.5)
add_text(s, 6.733, 4.6, 1.8, 0.35, "📄 PDF Output", size=12, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
add_text(s, 6.733, 5.0, 1.8, 1.5, "2-page official\nhospital report\ngenerated in\n180 milliseconds\n\nIncludes X-ray,\nheatmap, and\nAI findings", size=10, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 9: Clinical Features ✓")

# =====================================================================
# SLIDE 10: DATASET — Simple stats
# =====================================================================
s = new_slide()
slide_header(s, "Dataset", "What Data Did We Use?")
footer(s)

add_text(s, 0.9, 1.3, 11.5, 0.4, "Kermany et al. benchmark dataset — 5,856 real pediatric chest X-rays (children aged 1–5 years)", size=14, color=GRAY)

add_big_number(s, 0.9,  1.9, 2.85, 1.35, "5,856", "Total X-ray Images", BLUE)
add_big_number(s, 3.95, 1.9, 2.85, 1.35, "1,583", "Normal (Healthy)", TEAL)
add_big_number(s, 7.0,  1.9, 2.85, 1.35, "2,780", "Bacterial Pneumonia", RED)
add_big_number(s, 10.05,1.9, 2.85, 1.35, "1,493", "Viral Pneumonia", AMBER)

# Left: Data split
add_card(s, 0.9, 3.5, 5.7, 3.3)
add_text(s, 1.15, 3.7, 5.2, 0.35, "How We Split the Data", size=15, bold=True, color=DARK_TEXT)
add_bullet_points(s, 1.15, 4.15, 5.2, 2.5, [
    "Training set: 4,420 images (75%)\n  → AI learns from these",
    "Validation set: 819 images (14%)\n  → Used to tune settings during training",
    "Test set: 624 images (11%)\n  → Final performance evaluation (never seen before)",
    "We fixed a bug in the original Kaggle dataset\n  that only had 16 validation images!"
], size=12, color=GRAY, spacing=10)

# Right: Preprocessing
add_card(s, 6.833, 3.5, 5.7, 3.3)
add_text(s, 7.08, 3.7, 5.2, 0.35, "How We Prepared the Images", size=15, bold=True, color=DARK_TEXT)
add_bullet_points(s, 7.08, 4.15, 5.2, 2.5, [
    "Resized all images to 224 × 224 pixels\n  → Standard input size for DenseNet",
    "Converted grayscale to 3-channel RGB\n  → Required for ImageNet pretrained model",
    "Applied data augmentation:\n  rotation, flipping, zoom, shifting",
    "Balanced class weights to handle the\n  3:1 imbalance (more pneumonia than normal)"
], size=12, color=GRAY, spacing=10)

print("Slide 10: Dataset ✓")

# =====================================================================
# SLIDE 11: UML DESIGN DIAGRAMS (Two side by side)
# =====================================================================
s = new_slide()
slide_header(s, "System Design", "Software Engineering & UML Diagrams")
footer(s)

# Two diagrams side by side
add_card(s, 0.9, 1.3, 5.7, 5.5)
add_image_fit(s, 1.0, 1.4, 5.5, 4.5, "fig5_use_case.png")
add_text(s, 1.15, 5.95, 5.2, 0.6, "Use Case Diagram: Shows WHO uses the system\n(Radiologists, ER Doctors, Nurses) and WHAT they do", size=10, color=GRAY, align=PP_ALIGN.CENTER)

add_card(s, 6.833, 1.3, 5.7, 5.5)
add_image_fit(s, 6.933, 1.4, 5.5, 4.5, "fig7_activity_diagram.png")
add_text(s, 7.08, 5.95, 5.2, 0.6, "Activity Diagram: Shows the STEP-BY-STEP workflow\nfrom X-ray upload to PDF report generation", size=10, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 11: UML ✓")

# =====================================================================
# SLIDE 12: MORE DESIGN DIAGRAMS
# =====================================================================
s = new_slide()
slide_header(s, "System Design", "Class Structure & Data Flow")
footer(s)

add_card(s, 0.9, 1.3, 5.7, 5.5)
add_image_fit(s, 1.0, 1.4, 5.5, 4.5, "fig6_class_diagram.png")
add_text(s, 1.15, 5.95, 5.2, 0.6, "Class Diagram: Shows the code modules —\nClassifier, GradCAM, Radiomics, CURB65, PDFGenerator", size=10, color=GRAY, align=PP_ALIGN.CENTER)

add_card(s, 6.833, 1.3, 5.7, 5.5)
add_image_fit(s, 6.933, 1.4, 5.5, 4.5, "fig9_data_architecture.png")
add_text(s, 7.08, 5.95, 5.2, 0.6, "Data Architecture: All processing happens in memory\n→ No patient data saved to disk (HIPAA compliant)", size=10, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 12: More Design ✓")

# =====================================================================
# SLIDE 13: PROJECT TIMELINE
# =====================================================================
s = new_slide()
slide_header(s, "Project Planning", "12-Week Development Timeline")
footer(s)

# Gantt chart
add_card(s, 0.9, 1.3, 11.533, 3.0)
add_image_fit(s, 1.0, 1.35, 11.333, 2.9, "fig3_gantt_chart.png")

# 3 iteration cards
iters = [
    ("Iteration 1", "Weeks 1–4", "Data collection, preprocessing,\nand baseline CNN model\n(achieved 86.5% accuracy)", BLUE),
    ("Iteration 2", "Weeks 5–8", "DenseNet121 fine-tuning,\nGrad-CAM implementation,\nheart-shadow masking", RED),
    ("Iteration 3", "Weeks 9–12", "Streamlit UI, CURB-65 calculator,\nPDF report generation,\nfinal testing", TEAL),
]
for i, (title, weeks, desc, color) in enumerate(iters):
    x = 0.9 + i * 4.0
    add_card(s, x, 4.55, 3.6, 2.3)
    add_accent_bar(s, x + 0.15, 4.7, 3.3, color)
    add_text(s, x + 0.2, 4.8, 3.2, 0.3, title, size=15, bold=True, color=color)
    add_text(s, x + 0.2, 5.15, 3.2, 0.25, weeks, size=11, bold=True, color=DARK_TEXT)
    add_text(s, x + 0.2, 5.5, 3.2, 1.2, desc, size=11, color=GRAY)

print("Slide 13: Timeline ✓")

# =====================================================================
# SLIDE 14: TECH STACK — Simple icons + names
# =====================================================================
s = new_slide()
slide_header(s, "Technology Stack", "Tools & Technologies Used")
footer(s)

tools = [
    ("Python 3.12", "Core programming language", BLUE),
    ("TensorFlow / Keras", "Deep learning framework", BLUE),
    ("DenseNet121", "AI model for image classification", BLUE),
    ("OpenCV", "Image processing & heatmap overlay", TEAL),
    ("Streamlit", "Web-based clinical dashboard UI", TEAL),
    ("ReportLab", "Automated PDF report generation", TEAL),
    ("NumPy / Pandas", "Data manipulation & analysis", AMBER),
    ("Matplotlib / Seaborn", "Charts, graphs & visualizations", AMBER),
    ("scikit-learn", "Metrics, evaluation & splitting", AMBER),
    ("Git", "Version control & collaboration", GRAY),
]
for i, (name, desc, color) in enumerate(tools):
    row = i // 5
    col = i % 5
    x = 0.9 + col * 2.45
    y = 1.3 + row * 3.0
    add_card(s, x, y, 2.2, 2.6)
    add_accent_bar(s, x + 0.15, y + 0.12, 1.9, color)
    add_text(s, x + 0.15, y + 0.3, 1.9, 0.35, name, size=13, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.15, y + 0.75, 1.9, 1.5, desc, size=10, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 14: Tech Stack ✓")

# =====================================================================
# SLIDE 15: FUTURE SCOPE
# =====================================================================
s = new_slide()
slide_header(s, "Future Scope", "What's Next?")
footer(s)

future = [
    ("🌐", "Multi-Hospital Testing", "Test our system across multiple\nhospitals worldwide to prove\nit works on different X-ray\nmachines and populations.", BLUE),
    ("🏥", "Hospital System Integration", "Connect directly to hospital\nPACS/DICOM imaging systems\nso doctors don't need to\nmanually upload images.", RED),
    ("🤖", "AI Report Writing", "Use large language models\n(like GPT/Gemini) to auto-write\nradiology impression reports\nfrom the AI findings.", TEAL),
    ("📱", "Mobile App", "Build a lightweight mobile app\nfor rural clinics where there\nare no specialist radiologists\navailable on-site.", AMBER),
]
for i, (icon, title, desc, color) in enumerate(future):
    x = 0.9 + i * 3.1
    add_card(s, x, 1.3, 2.85, 5.4)
    add_accent_bar(s, x + 0.15, 1.45, 2.55, color)
    add_text(s, x + 0.2, 1.6, 2.45, 0.35, icon, size=30, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.2, 2.1, 2.45, 0.35, title, size=14, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.2, 2.6, 2.45, 3.5, desc, size=12, color=GRAY, align=PP_ALIGN.CENTER)

print("Slide 15: Future Scope ✓")

# =====================================================================
# SLIDE 16: THANK YOU (Dark)
# =====================================================================
s = new_slide(dark=True)
footer(s, dark=True)

logo2 = fig("bu_logo.png")
if logo2:
    s.shapes.add_picture(logo2, Inches(5.6), Inches(0.6), Inches(2.0), Inches(0.68))

add_text(s, 0.9, 1.8, 11.5, 0.6, "Thank You!", size=42, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s, 0.9, 2.5, 11.5, 0.5, "Questions & Feedback Welcome", size=18, color=LIGHT_TEXT, align=PP_ALIGN.CENTER)

# Summary card
add_card(s, 2.5, 3.3, 8.333, 2.8, bg=RGBColor(22, 36, 58), border=RGBColor(40, 60, 90))

tf = add_multiline(s, 2.8, 3.5, 7.733, 2.4, [
    "PROJECT HIGHLIGHTS",
    "",
    "▸  96.5% Sensitivity — catches nearly every pneumonia case",
    "▸  Visual Explainability — doctors can SEE why the AI decided",
    "▸  Heart Shadow Fix — reduces false alarms by 85%+",
    "▸  Treatment Guidance — bacterial vs viral protocols",
    "▸  CURB-65 Severity — instant risk scoring for triage",
    "▸  180ms PDF Reports — instant hospital documentation"
], size=12, color=LIGHT_TEXT, spacing=6)
tf.paragraphs[0].runs[0].font.color.rgb = TEAL
tf.paragraphs[0].runs[0].font.bold = True
tf.paragraphs[0].runs[0].font.size = Pt(10)

# Bottom team info
add_text(s, 0.9, 6.3, 11.5, 0.3, "Aman Raj (E23CSEU0928)  &  Raaghav Sharma (E23CSEU0914)", size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s, 0.9, 6.65, 11.5, 0.3, "Mentor: Sarthak Mishra   |   Dean, SCSET: Dr. Abhay Bansal   |   Bennett University, November 2026", size=11, color=LIGHT_TEXT, align=PP_ALIGN.CENTER)

print("Slide 16: Thank You ✓")

# =====================================================================
# SAVE
# =====================================================================
prs.save(OUT)
print(f"\n✅ Saved: {OUT}")
print(f"   Size: {os.path.getsize(OUT) / 1024:.0f} KB")

import shutil
shutil.copyfile(OUT, OUT2)
print(f"✅ Copied to: {OUT2}")
print(f"\n🎯 Total slides: {slide_num[0]}")
print("Done!")
