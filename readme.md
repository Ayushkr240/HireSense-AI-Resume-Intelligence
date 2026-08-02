# 🧠 HireSense – AI Powered Resume Intelligence System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green?style=for-the-badge)
![NLP](https://img.shields.io/badge/NLP-spaCy%20%7C%20NLTK-orange?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-red?style=for-the-badge&logo=scikit-learn)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

</p>

---

## 📌 Overview

**HireSense** is an AI-powered Resume Intelligence System that automates the entire resume screening process using **Natural Language Processing (NLP)** and **Machine Learning**.

The project mimics the workflow of modern **Applicant Tracking Systems (ATS)** used by recruiters to efficiently screen and rank candidates.

It performs:

- 📄 Resume Parsing
- 🧠 Skill Extraction
- 🎯 Resume–Job Description Matching
- 📊 Candidate Ranking
- 🚨 Fake Resume / Keyword Stuffing Detection

---

# ✨ Features

| Feature               | Description                                                                               |
| --------------------- | ----------------------------------------------------------------------------------------- |
| 📄 Resume Parser      | Extracts text from PDF resumes and cleans the content                                     |
| 🧠 Skill Extraction   | Identifies technical skills using NLP techniques                                          |
| 🎯 Resume–JD Matching | Calculates similarity between resume and job description using TF-IDF & Cosine Similarity |
| 📊 Resume Ranking     | Generates an overall candidate score (0–100)                                              |
| 🚨 Anomaly Detection  | Detects fake or keyword-stuffed resumes                                                   |

---

# 🏗️ System Architecture

```
                PDF Resume
                     │
                     ▼
        ┌────────────────────┐
        │ Resume Parser      │
        └────────────────────┘
                     │
                     ▼
        ┌────────────────────┐
        │ Skill Extractor    │
        └────────────────────┘
                     │
                     ▼
        ┌────────────────────┐
        │ Similarity Engine  │
        └────────────────────┘
                     │
                     ▼
        ┌────────────────────┐
        │ Resume Ranker      │
        └────────────────────┘
                     │
                     ▼
        ┌────────────────────┐
        │ Anomaly Detector   │
        └────────────────────┘
                     │
                     ▼
          Final Candidate Report
```

---

# 📂 Project Structure

```
HireSense/
│
├── data/
│   └── resumes_raw/
│
├── nlp/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── similarity_engine.py
│
├── ml/
│   ├── resume_ranker.py
│   └── anomaly_detector.py
│
└── README.md
```

---

# ⚙️ Tech Stack

### Programming Language

- Python

### NLP

- spaCy
- NLTK
- PyPDF2

### Machine Learning

- Scikit-Learn
- TF-IDF Vectorizer
- Cosine Similarity

### Data Processing

- Pandas
- NumPy

### Detection Techniques

- Statistical Anomaly Detection
- Isolation-Based Detection

---

# 🚀 Installation

## 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/HireSense.git

cd HireSense
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

---

## 3️⃣ Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install numpy==1.24.4 pandas nltk PyPDF2 "spacy<3.7" "pydantic<2.0" scikit-learn
```

---

## 5️⃣ Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

---

# ▶️ Running the Project

Run each module sequentially.

### Resume Parsing

```bash
python nlp/resume_parser.py
```

---

### Skill Extraction

```bash
python nlp/skill_extractor.py
```

---

### Resume–JD Similarity

```bash
python nlp/similarity_engine.py
```

---

### Resume Ranking

```bash
python -m ml.resume_ranker
```

---

### Fake Resume Detection

```bash
python -m ml.anomaly_detector
```

---

# 📈 Workflow

```
Resume PDF
      │
      ▼
Text Extraction
      │
      ▼
Cleaning & Preprocessing
      │
      ▼
Skill Extraction
      │
      ▼
Resume ↔ Job Description Matching
      │
      ▼
Candidate Score Generation
      │
      ▼
Fake Resume Detection
      │
      ▼
Final ATS Report
```

---

# 📊 Sample Output

```
=============================
Resume Score : 86.4 / 100
=============================

Matched Skills:
✔ Python
✔ SQL
✔ Machine Learning
✔ Pandas
✔ Scikit-Learn

Resume Similarity : 82.6%

Candidate Status :
Highly Recommended

Resume Authenticity :
NORMAL
```

Example of suspicious resume:

```
Resume Score : 43.2

Resume Similarity : 91%

Resume Authenticity :
⚠️ SUSPICIOUS
```

---

# 💡 Machine Learning Concepts Used

- Natural Language Processing (NLP)
- Resume Parsing
- Skill Extraction
- Text Vectorization
- TF-IDF
- Cosine Similarity
- Feature Engineering
- Statistical Scoring
- Candidate Ranking
- Anomaly Detection

---

# 🎯 Resume Worthy Highlights

- Built an **AI-powered Applicant Tracking System (ATS)** capable of parsing resumes and extracting technical skills.
- Implemented **TF-IDF** and **Cosine Similarity** to match resumes with job descriptions.
- Designed a candidate ranking engine generating recruiter-friendly scores.
- Developed an anomaly detection module to identify keyword stuffing and fake resumes.
- Built the project using **Python, spaCy, NLTK, Pandas, and Scikit-Learn**.

---

# 🔮 Future Enhancements

- 🌐 Flask / FastAPI Web Application
- 📊 Recruiter Dashboard
- ☁️ Database Integration
- 📁 Resume Upload Portal
- 📧 Email Notification System
- 🤖 Deep Learning-Based Resume Ranking
- 📈 Analytics Dashboard
- 🔄 Automatic Model Retraining

---

# 👨‍💻 Author

**Ayush Kumar**

🎓 B.Tech CSE (2nd Year)

💻 Machine Learning | Software Development | AI Enthusiast

---

## ⭐ If you found this project useful, consider giving it a Star!
