import easyocr

reader = easyocr.Reader(['en'], gpu=False)

def read_printed(image_path):
    results = reader.readtext(image_path, detail=0, paragraph=False)
    return " ".join(results)
