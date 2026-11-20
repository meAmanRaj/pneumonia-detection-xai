import os, sys, shutil, zipfile

TEMPLATE_DOCX = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/.user_uploaded/media_1795192042396_561f3c4a.docx"
OUTPUT_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports"
OUTPUT_DOCX = os.path.join(OUTPUT_DIR, "Bennett_University_Team25_Pneumonia_Detection_Project_Report.docx")
FIGURES_DIR = os.path.join(OUTPUT_DIR, "figures")
TEMP_DIR = os.path.join(OUTPUT_DIR, "temp_docx_build")

if os.path.exists(TEMP_DIR):
    shutil.rmtree(TEMP_DIR)
os.makedirs(TEMP_DIR, exist_ok=True)

with zipfile.ZipFile(TEMPLATE_DOCX, 'r') as zin:
    zin.extractall(TEMP_DIR)

print("Template extracted to temp dir successfully.")
