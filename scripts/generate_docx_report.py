import os
import zipfile
import shutil
import xml.etree.ElementTree as ET
from PIL import Image

TEMPLATE_DOCX = "/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/.user_uploaded/media_1795192042396_561f3c4a.docx"
OUTPUT_DOCX = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/Bennett_University_Team25_Pneumonia_Detection_Project_Report.docx"
FIGURES_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/figures"
EXTRACT_DIR = "/Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai/reports/temp_docx"

print("Docx generator initialized...")
