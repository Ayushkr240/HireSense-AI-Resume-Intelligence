import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from nlp.skill_extractor import extract_skills
from nlp.similarity_engine import calculate_similarity

WEIGHTS = {
    "skill_match": 0.6,
    "similarity": 0.4
}

REQUIRED_SKILLS = [
    "python", "machine learning", "sql", "flask", "pandas"
]

def rank_resume(resume_text, jd_text):
    skills = extract_skills(resume_text)
    matched = sum([1 for s in REQUIRED_SKILLS if s in skills])

    skill_score = matched / len(REQUIRED_SKILLS)
    similarity_score = calculate_similarity(resume_text, jd_text)

    final_score = (
        skill_score * WEIGHTS["skill_match"] +
        similarity_score * WEIGHTS["similarity"]
    )

    return round(final_score * 100, 2)

if __name__ == "__main__":
    resume = "Python developer skilled in machine learning, pandas, flask and sql."
    jd = "Hiring python engineer with strong machine learning and data skills."

    print("Final Resume Score:", rank_resume(resume, jd))
