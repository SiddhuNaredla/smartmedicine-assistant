from .metrics import char_accuracy, word_accuracy, wer

def evaluate(gt_text, ocr_text):
    return {
        "char_accuracy": round(char_accuracy(gt_text, ocr_text) * 100, 2),
        "word_accuracy": round(word_accuracy(gt_text, ocr_text) * 100, 2),
        "WER": round(wer(gt_text, ocr_text) * 100, 2)
    }
