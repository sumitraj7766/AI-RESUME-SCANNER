import pdfplumber
import re
import pandas as pd
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")
def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text
def extract_email(text):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    match = re.search(pattern, text)
    return match.group() if match else None
def extract_phone(text):
    pattern = r'\+?\d[\d\s-]{8,}\d'
    match = re.search(pattern, text)
    return match.group() if match else None
def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None
def extract_skills(text):
    skill_list = ["Python", "C++", "Java", "SQL", "Machine Learning", "Deep Learning", "Excel", "Power BI", "Communication"]
    skills_found = [skill for skill in skill_list if skill.lower() in text.lower()]
    return skills_found

def extract_education(text):
    education_keywords = ["B.Tech", "M.Tech", "B.E", "M.E", "MBA", "B.Sc", "M.Sc"]
    edu_found = [edu for edu in education_keywords if edu.lower() in text.lower()]
    return edu_found

def extract_experience(text):
    exp_keywords = ["Internship", "Experience", "Project", "Worked at", "Company"]
    exp_found = [exp for exp in exp_keywords if exp.lower() in text.lower()]
    return exp_found

def extract_resume_data(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    
    data = {
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Phone": extract_phone(text),
        "Skills": ', '.join(extract_skills(text)),
        "Education": ', '.join(extract_education(text)),
        "Experience": ', '.join(extract_experience(text))
    }
    return data
import os

# Folder containing resumes
resume_folder = "resumes"  # create a 'resumes' folder and put PDFs inside
results = []

for file in os.listdir(resume_folder):
    if file.endswith(".pdf"):
        pdf_path = os.path.join(resume_folder, file)
        data = extract_resume_data(pdf_path)
        results.append(data)

# Save to Excel
df = pd.DataFrame(results)
df.to_excel("results/resume_results.xlsx", index=False)
print("All resumes processed and saved in results/resume_results.xlsx")
