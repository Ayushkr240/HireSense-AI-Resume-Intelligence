import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "machine learning", "deep learning", "sql",
    "flask", "django", "pandas", "numpy", "excel",
    "data analysis", "power bi", "tableau",
    "html", "css", "javascript", "react", "node"
]

def extract_skills(text):
    text = text.lower()
    found_skills = {}

    for skill in SKILLS:
        if skill in text:
            found_skills[skill] = text.count(skill)

    return found_skills

if __name__ == "__main__":
    sample_text = """
    Python developer skilled in Machine Learning, Pandas, Flask and SQL.
    """
    print(extract_skills(sample_text))
