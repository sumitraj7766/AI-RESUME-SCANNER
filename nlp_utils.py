import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\n+', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-z0-9 @.-]', '', text)
    return text

def extract_email(text):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    match = re.findall(pattern, text)
    return match[0] if match else None

def extract_skills(text, skills_list):
    return [skill for skill in skills_list if skill in text]
