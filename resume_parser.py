import pdfplumber
from docx import Document
from nlp_utils import clean_text

def extract_text(file_path):
    if file_path.endswith('currculum-cv-template-with-flat-design-1.pdf'):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    elif file_path.endswith('.docx'):
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])
    elif file_path.endswith('.txt'):
        with open(file_path, 'r') as f:
            return f.read()
    else:
        return ""
