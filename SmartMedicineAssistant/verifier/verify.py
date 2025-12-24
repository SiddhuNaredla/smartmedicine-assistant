import re
from rapidfuzz import fuzz
import json
from config import MEDICINE_DB_PATH
from groq import Groq
import json

# Initialize your LLM client

# client = Groq(api_key="")

def verify_medicines(clarified_text, detected_text):
    """
    Sends both clarified prescription and detected medicines to the LLM.
    LLM returns a JSON array for medicine verification.
    """
    prompt = f"""
SYSTEM ROLE:
You are a strict JSON generator.

RULES (ABSOLUTE):
- NEVER return an empty list if INPUT A contains medicines
- ALWAYS create one output object per medicine in INPUT A
- Medicine names must come ONLY from INPUT A
- INPUT B is used ONLY to decide matching
- Fix OCR errors mentally

TASK:
Compare clarified prescription medicines with detected OCR medicines.

INPUT A (Clarified Prescription):
{clarified_text}
INPUT B (Detected Medicine OCR Text):
{detected_text}

OUTPUT RULES:
- Output valid JSON only
- Start with '[' and end with ']'
- No markdown
- No explanation
- No code

MATCHING LOGIC:
- If medicine from INPUT A appears in INPUT B (even partially or with OCR errors):
    matched = "Yes"
    score = number between 75 and 90
    purpose = short medical purpose
- Else:
    matched = "No"
    score = 0
    purpose = "-"

JSON FORMAT:

[
  {{
    "detected": "<medicine name from INPUT A>",
    "matched": "Yes or No",
    "score": number,
    "purpose": "text or '-'"
  }}
]
"""



    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=500
    )

    # Get LLM output
    llm_output = response.choices[0].message.content.strip()
    print("LLM RAW OUTPUT:")
    print(llm_output)
    # Convert JSON string to Python object
    try:
        verification = json.loads(llm_output)
    except Exception as e:
        print("Error parsing LLM output:", e)
        verification = []

    return verification
