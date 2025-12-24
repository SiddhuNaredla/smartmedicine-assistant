import re

def extract_medicine_lines(text):
    """
    Extract ONLY medicine lines and ignore all irrelevant OCR text.
    """

    # Normalize spacing
    text = re.sub(r"\s+", " ", text)

    # EXTRACT all possible lines using patterns
    patterns = [
        r"[A-Za-z]{3,20}\s*\d{2,4}\s*mg",          # augmentin 625 mg
        r"[A-Za-z]{3,20}\s*\d{1,2}\s*ml",          # syrup 10 ml
        r"(tab|tablet|cap|capsule)\s+[A-Za-z]+",   # tab augmentin
        r"paracetamol", r"amoxicillin", r"augmentin",
        r"pantoprazole", r"ors", r"sos", r"fever", r"after food"
    ]

    words = text.split()
    chunks = []
    current = []

    for word in words:
        current.append(word)
        line = " ".join(current)

        if any(re.search(p, line, re.IGNORECASE) for p in patterns):
            chunks.append(line)
            current = []  # reset after capturing a line

    # dedupe + clean
    clean = []
    for c in chunks:
        c = c.strip()
        if len(c.split()) >= 2 and c not in clean:
            clean.append(c)

    return "\n".join(clean)
