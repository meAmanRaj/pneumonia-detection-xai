#!/usr/bin/env python3
"""
Clean, accurate exporter from build_full_document_content.py to Markdown artifact.
"""

import os
import re

base_dir = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai"
content_script = os.path.join(base_dir, "scripts/build_full_document_content.py")

with open(content_script, "r", encoding="utf-8") as f:
    lines = f.readlines()

start_idx = 0
end_idx = len(lines)
for idx, line in enumerate(lines):
    if "# COVER PAGE" in line:
        start_idx = idx
    if "full_body_xml =" in line:
        end_idx = idx

body_code = "".join(lines[start_idx:end_idx])

header_code = '''
b = []

def esc(text):
    return str(text)

def p(text, style=None, bold=False, italic=False, underline=False, align=None, page_break_before=False, space_after=120, space_before=0, first_line_indent=0, left_indent=0, size=None):
    prefix = ""
    suffix = ""
    if bold:
        prefix += "**"
        suffix = "**" + suffix
    if italic:
        prefix += "*"
        suffix = "*" + suffix
    if underline:
        prefix += "<u>"
        suffix = "</u>" + suffix
    content = f"{prefix}{text}{suffix}"
    if align == "center" or style in ["FrontHeading", "Heading1", "Heading2"]:
        return "<div align=\\"center\\">\\n\\n" + content + "\\n\\n</div>\\n\\n"
    elif align == "right":
        return "<div align=\\"right\\">\\n\\n" + content + "\\n\\n</div>\\n\\n"
    return content + "\\n\\n"

def h(level, text, page_break=False):
    style = f"Heading{level}" if isinstance(level, int) else level
    if level == 1:
        return f"<div align=\\"center\\">\\n\\n# <u>{text}</u>\\n\\n</div>\\n\\n"
    elif level == 2:
        return f"<div align=\\"center\\">\\n\\n## <u>{text}</u>\\n\\n</div>\\n\\n"
    else:
        return f"<div align=\\"center\\">\\n\\n### **{text}**\\n\\n</div>\\n\\n"

def bullet(text):
    return f"- {text}\\n"

def tbl(headers, rows, col_widths=None):
    res = []
    res.append("| " + " | ".join(headers) + " |")
    res.append("| " + " | ".join([":---"] * len(headers)) + " |")
    for row in rows:
        res.append("| " + " | ".join([str(c).replace('\\n', '<br>') for c in row]) + " |")
    return "\\n".join(res) + "\\n\\n"

def cap(label, num, title):
    return "<div align=\\"center\\">\\n\\n*" + f"{label} {num}: {title}" + "*\\n\\n</div>\\n\\n"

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
    path = f"/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/{fname}"
    return "<div align=\\"center\\">\\n\\n" + f"![{descr}]({path})" + "\\n\\n</div>\\n\\n"

def code_box(lines):
    return "```\\n" + "\\n".join(lines) + "\\n```\\n\\n"

def toc_entry(title, page, level=1):
    dots = ". " * max(2, (38 - len(title)//2))
    indent = "&nbsp;&nbsp;&nbsp;&nbsp;" * (level - 1)
    return f"{indent}**{title}** <font color='#64748B'>{dots}</font> **{page}**  \\n"

def lot_entry(title, page):
    dots = ". " * max(2, (38 - len(title)//2))
    return f"**{title}** <font color='#64748B'>{dots}</font> **{page}**  \\n"

def lof_entry(title, page):
    dots = ". " * max(2, (38 - len(title)//2))
    return f"**{title}** <font color='#64748B'>{dots}</font> **{page}**  \\n"
'''

footer_code = '''
import os
final_md = []
for item in b:
    if not isinstance(item, str):
        continue
    if item.startswith('<w:sectPr') or '<w:sectPr' in item:
        final_md.append('\\n---\\n\\n')
    elif '<wp:docPr id="1"' in item or 'Picture 1' in item:
        final_md.append('<div align="center">\\n\\n<img src="/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/bu_logo.png" width="180" alt=""/>\\n\\n</div>\\n\\n')
    elif item.startswith('<w:'):
        continue
    else:
        final_md.append(item)

out_path = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/Bennett_University_Team25_Pneumonia_Detection_Project_Report.md"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("".join(final_md))

print("Successfully generated Markdown report!")
print("File size:", os.path.getsize(out_path), "bytes")
'''

compiled_py = header_code + "\n" + body_code + "\n" + footer_code
temp_runner = os.path.join(base_dir, "scripts/run_clean_md_export.py")
with open(temp_runner, "w", encoding="utf-8") as f:
    f.write(compiled_py)

print("Created runner:", temp_runner)
