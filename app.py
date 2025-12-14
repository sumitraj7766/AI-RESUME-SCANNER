import os
import pandas as pd
from resume_parser import extract_text
from nlp_utils import clean_text, extract_email, extract_skills

# List of skills to detect
skills_list = ['python', 'java', 'machine learning', 'sql', 'excel']

resumes_folder = 'resumes/'
results = []

print("Starting Resume Scanner...")

# ------------------ LOOP THROUGH RESUMES ------------------
for file in os.listdir(resumes_folder):   # 'file' is defined here
    file_path = os.path.join(resumes_folder, file)
    text = extract_text(file_path)
    text_clean = clean_text(text)
    
    email = extract_email(text_clean)
    skills_found = extract_skills(text_clean, skills_list)
    
    results.append({
        'File': file,
        'Email': email,
        'Skills': skills_found
    })
    
    # This print must be inside the loop
    print(f"Processed resume: {file}")

# ------------------ SAVE RESULTS ------------------
if not os.path.exists('results'):
    os.makedirs('results')

df = pd.DataFrame(results)
df.to_excel('results/resume_results.xlsx', index=False)

print("Done! Results saved in results/resume_results.xlsx")
