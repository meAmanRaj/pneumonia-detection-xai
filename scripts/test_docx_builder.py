import zipfile
import xml.etree.ElementTree as ET

template_path = '/Users/amanraj/.gemini/antigravity/brain/c7773587-cad5-475f-af54-5ca460ac2fca/.user_uploaded/media_1795192042396_561f3c4a.docx'

with zipfile.ZipFile(template_path, 'r') as zin:
    print("Template verified, total files:", len(zin.namelist()))
