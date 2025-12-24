🧠 HireSense – AI Powered Resume Intelligence System

HireSense is an AI-driven Resume Screening Platform that automates resume parsing, skill extraction, job matching, candidate ranking and fake-resume detection.

It simulates how modern Applicant Tracking Systems (ATS) work in real companies.

🚀 Features
Module Description
Resume Parser Extracts and cleans text from PDF resumes
Skill Extraction Engine Identifies technical skills using NLP
Resume–JD Matching Calculates similarity using TF-IDF + Cosine Similarity
Resume Ranking Engine Generates final candidate score (0–100)
Anomaly Detection Detects fake / keyword-stuffed resumes
🏗️ Project Architecture
resume_parser → skill_extractor → similarity_engine → resume_ranker → anomaly_detector

📂 Folder Structure
02_HIRESENSE/
│
├── data/resumes_raw/
├── nlp/
│ ├── resume_parser.py
│ ├── skill_extractor.py
│ └── similarity_engine.py
│
├── ml/
│ ├── resume_ranker.py
│ └── anomaly_detector.py
│
└── README.md

🛠️ Tech Stack

Python

Pandas, NLTK, spaCy

Scikit-Learn

TF-IDF, Cosine Similarity

Isolation & Statistical Anomaly Detection

⚙️ Setup Instructions
python -m venv venv
venv\Scripts\activate
pip install numpy==1.24.4 pandas nltk PyPDF2 "spacy<3.7" "pydantic<2.0" scikit-learn
python -m spacy download en_core_web_sm

▶️ How to Run
python nlp/resume_parser.py
python nlp/skill_extractor.py
python nlp/similarity_engine.py
python -m ml.resume_ranker
python -m ml.anomaly_detector

📊 Example Output
Final Resume Score: 86.4
Fake Resume: SUSPICIOUS
Real Resume: NORMAL

🎯 Resume Impact

Developed an AI-powered resume screening system with NLP-based skill extraction, TF-IDF similarity matching, candidate ranking and fake resume detection.

🔮 Future Scope

Flask Web App Interface

Recruiter Dashboard

Database Integration

Resume Upload API

Model Retraining Module

👤 Author

Ayush Kumar
B.Tech CSE – 2nd Year
Machine Learning & Software Development Enthusiast
