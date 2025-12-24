import re

def clean_ocr_text(text):
    """
    Aggressive cleaning of OCR handwritten text.
    """

    text = text.lower()

    replace_map = {
        "ulavulanic": "clavulanic",
        "amoxiece": "amoxicillin",
        "amoxicc": "amoxicillin",
        "7do31": "twice",
        "hiowi": "daily",
        "evertf": "every",
        "mglt": "mg",
        "daeacetomoe": "paracetamol",
        "daacetomoe": "paracetamol",
        "500 ": "500 ",
        "125 ": "125 ",
        "makkawren": "paracetamol",
        "temp": "temperature",
    }

    for wrong, right in replace_map.items():
        text = text.replace(wrong, right)

    # remove noise
    text = re.sub(r"[^a-zA-Z0-9/\s\.]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text
