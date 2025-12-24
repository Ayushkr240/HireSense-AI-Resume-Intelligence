import os
import re
import nltk
from PyPDF2 import PdfReader

nltk.download('stopwords')
from nltk.corpus import stopwords

STOP_WORDS = set(stopwords.words('english'))

def extract_text_from_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    words = [w for w in text.split() if w not in STOP_WORDS]
    return " ".join(words)

def process_resumes(folder):
    data = {}
    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            path = os.path.join(folder, file)
            raw = extract_text_from_pdf(path)
            clean = clean_text(raw)
            data[file] = clean
    return data

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, "..", "data", "resumes_raw")

    resumes = process_resumes(DATA_DIR)
    for name, content in resumes.items():
        print("\n---", name, "---\n")
        print(content[:400])
