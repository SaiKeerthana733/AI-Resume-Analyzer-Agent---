import pdfplumber
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_skills(text, skill_list):
    doc = nlp(text.lower())
    found = [skill for skill in skill_list if skill.lower() in doc.text]
    return found

def ats_score(resume_skills, jd_skills):
    matched = len(set(resume_skills) & set(jd_skills))
    return round((matched / len(jd_skills)) * 100, 2) if jd_skills else 0