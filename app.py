from flask import Flask, render_template, request
from utils.ai import analyze_resume
import PyPDF2

app = Flask(__name__)

def extract_text(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        jd_file = request.files["jd"]
        resume_file = request.files["resume"]

        jd_text = extract_text(jd_file)
        resume_text = extract_text(resume_file)

        result = analyze_resume(jd_text, resume_text)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)