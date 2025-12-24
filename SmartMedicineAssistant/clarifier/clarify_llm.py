from groq import Groq

# Create LLM client once
# client = Groq(api_key="")   # <--- PUT YOUR KEY HERE


def clarify_with_llm(text):
    if not text or text.strip() == "":
        return "No medicine text available."

    prompt = f"""
You are a medical prescription expert.

You will receive raw OCR medicine text (possibly noisy).
Your job:

- Correct medicine spellings.
- Fix dosage (mg, ml, tablets).
- Fix missing symbols.
- Infer correct usage instructions (after food, before breakfast, twice daily, SOS for fever, etc.)
- Remove all noise and unwanted text.

FORMAT RULE:
Return ONLY lines in the format:

Medicine - Dosage - Instructions

Input:
{text}

Output:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # updated model
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=300
    )

    # Access content correctly
    cleaned = response.choices[0].message.content.strip()

    final_lines = []
    for line in cleaned.split("\n"):
        line = line.strip()
        if "-" in line and len(line.split()) >= 3:
            final_lines.append(line)

    if not final_lines:
        return "Unable to extract medicines."

    return "\n".join(final_lines)
