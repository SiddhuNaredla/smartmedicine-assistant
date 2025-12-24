import os
from flask import Flask, render_template, request, redirect, url_for
from config import UPLOAD_FOLDER, USE_LLM
from ocr.handwritten_ocr import read_handwritten
from ocr.printed_ocr import read_printed
from clarifier.clarify_rules import clarify_text
from clarifier.clarify_llm import clarify_with_llm
from verifier.verify import verify_medicines
from evaluation.evaluate import evaluate
import uuid
import json

# Ensure uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Optional LLM clarifier
llm_pipe = True if USE_LLM else False



def extract_medicines(text):
    """
    Extract medicine names by simple pattern matching:
    Example: 'Dolo 650', 'Azithromycin 500'
    """
    import re
    candidates = re.findall(r"[A-Za-z]+\s?\d{2,4}", text)
    cleaned = [c.strip() for c in candidates]
    return list(set(cleaned))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/process", methods=["POST"])
def process():
    pres_file = request.files.get("prescription")
    med_file = request.files.get("medicine")

    if pres_file is None:
        return "Please upload a prescription", 400

    # Save uploaded files
    pres_filename = f"{uuid.uuid4()}_{pres_file.filename}"
    pres_path = os.path.join(UPLOAD_FOLDER, pres_filename)
    pres_file.save(pres_path)

    med_filename = None
    med_path = None
    if med_file and med_file.filename != "":
        med_filename = f"{uuid.uuid4()}_{med_file.filename}"
        med_path = os.path.join(UPLOAD_FOLDER, med_filename)
        med_file.save(med_path)

    # OCR processing
    from utils.ocr_cleaner import clean_ocr_text

    raw_ocr = read_handwritten(pres_path)
    prescription_text = clean_ocr_text(raw_ocr)
    printed_text = read_printed(med_path) if med_path else ""

    # Clarify
    if USE_LLM:
        from utils.helpers import extract_medicine_lines

        filtered_text = extract_medicine_lines(prescription_text)

        if filtered_text.strip() == "":
            filtered_text = prescription_text

        clarified_text = clarify_with_llm(filtered_text)

    else:
        clarified_text = clarify_text(prescription_text)
        print("llm not working")

    clarified_text = "\n".join(
    [line for line in clarified_text.split("\n") if len(line.split()) >= 3]
)
    # Extract medicines
    prescribed_meds = extract_medicines(clarified_text)
    detected_meds = extract_medicines(printed_text)

    # Verification
    verification = verify_medicines(prescribed_meds, detected_meds)


    # Accuracy metrics (if sample ground truth available)
    # In real submission: you compare with known sample text
    accuracy_metrics = evaluate(prescription_text, clarified_text)

    return render_template(
        "results.html",
        pres_raw=prescription_text,
        clarified=clarified_text,
        printed=printed_text,
        prescribed_list=prescribed_meds,
        detected_list=detected_meds,
        verification=verification,
        accuracy=accuracy_metrics,
    )


if __name__ == "__main__":
    app.run(debug=True)
