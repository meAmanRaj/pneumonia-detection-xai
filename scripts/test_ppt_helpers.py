import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(blank_layout)

# Test title
txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(11.333), Inches(1))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "Hello World"
p.font.size = Pt(28)
p.font.bold = True
prs.save("/tmp/test_out.pptx")
print("Saved /tmp/test_out.pptx successfully")
