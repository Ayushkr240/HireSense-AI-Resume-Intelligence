import sys, os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)

from flask import Flask, render_template, request
from nlp.resume_parser import extract_text_from_pdf, clean_text
from ml.resume_ranker import rank_resume
from ml.anomaly_detector import detect_anomaly

app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"))



UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    anomaly = None

    if request.method == "POST":
        resume = request.files["resume"]
        jd_text = request.form["jd"]

        path = os.path.join(UPLOAD_FOLDER, resume.filename)
        resume.save(path)

        raw = extract_text_from_pdf(path)
        clean = clean_text(raw)

        result = rank_resume(clean, jd_text)
        anomaly = detect_anomaly(clean)

    return render_template("index.html", score=result, anomaly=anomaly)

if __name__ == "__main__":
    app.run(debug=True)
