from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, jd_text):
    documents = [resume_text, jd_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform(documents)
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return round(score, 2)

if __name__ == "__main__":
    resume = "Python developer with experience in machine learning, pandas and flask."
    jd = "Looking for a Python engineer skilled in machine learning and data analysis."

    print("Similarity Score:", calculate_similarity(resume, jd))
