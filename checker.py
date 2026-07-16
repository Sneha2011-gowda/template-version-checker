import docx
import pdfplumber
import re
import json

def load_master():
    with open('master_templates.json', 'r') as f:
        return json.load(f)

def extract_template_id_word(file_path):
    doc = docx.Document(file_path)
    full_text = ""
    for para in doc.paragraphs[:5]:
        full_text += para.text + "\n"
    for section in doc.sections:
        if section.header.paragraphs:
            full_text += section.header.paragraphs[0].text
    match = re.search(r'(TPL-[A-Z0-9\-]+-V\d+)', full_text, re.IGNORECASE)
    return match.group(1).upper() if match else None

def extract_template_id_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages[:2]:
            text += page.extract_text() + "\n"
    match = re.search(r'(TPL-[A-Z0-9\-]+-V\d+)', text, re.IGNORECASE)
    return match.group(1).upper() if match else None

def extract_template_id(file_path):
    if file_path.endswith('.docx'):
        return extract_template_id_word(file_path)
    elif file_path.endswith('.pdf'):
        return extract_template_id_pdf(file_path)
    return None

def check_version(template_id):
    master = load_master()
    if template_id not in master:
        return {"status": "Unknown", "msg": f"❌ Template ID {template_id} not found"}
    if master[template_id]["status"] == "Latest":
        return {"status": "OK", "msg": f"✅ {template_id} is Latest"}
    else:
        latest = master[template_id]["latest"]
        return {"status": "OLD", "msg": f"⚠️ You are using {template_id}. Latest is {latest}"}