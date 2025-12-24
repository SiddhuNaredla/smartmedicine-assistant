import re

RULES = {
    r"\bOD\b": "once daily",
    r"\bBD\b": "twice daily",
    r"\bTDS\b": "thrice daily",
    r"\bQID\b": "four times daily",
    r"\bSOS\b": "when required",
    r"\bHS\b": "at bedtime",
    r"\bPRN\b": "as needed",
}

def clarify_text(text):
    t = text
    for rule, repl in RULES.items():
        t = re.sub(rule, repl, t, flags=re.IGNORECASE)
    return t
