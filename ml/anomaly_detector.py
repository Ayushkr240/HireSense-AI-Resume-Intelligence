from collections import Counter
import numpy as np

def detect_anomaly(resume_text):
    words = resume_text.lower().split()
    total_words = len(words)
    freq = Counter(words)

    most_common_word, most_common_count = freq.most_common(1)[0]
    repetition_ratio = most_common_count / total_words

    # Heuristic threshold
    if repetition_ratio > 0.25:
        return "SUSPICIOUS"
    return "NORMAL"

if __name__ == "__main__":
    fake_resume = "python python python python python python python python python python"
    real_resume = "Python developer with experience in flask, sql and machine learning projects."

    print("Fake Resume:", detect_anomaly(fake_resume))
    print("Real Resume:", detect_anomaly(fake_resume + " projects projects projects projects"))
    print("Real Resume:", detect_anomaly(real_resume))
