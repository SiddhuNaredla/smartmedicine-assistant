import easyocr

reader = easyocr.Reader(['en'], gpu=False)

def read_handwritten(image_path):
    results = reader.readtext(image_path, detail=0, paragraph=True)
    return "\n".join(results)
