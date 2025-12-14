from resume_parser import extract_text_from_pdf
from nlp_utils import clean_text

text = extract_text_from_pdf("curriculum-cv-template-with-flat-design-1.pdf")
cleaned = clean_text(text)

print(cleaned[:500])

