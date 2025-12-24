def char_accuracy(gt, pred):
    correct = sum(1 for a, b in zip(gt, pred) if a == b)
    return correct / max(len(gt), 1)

def word_accuracy(gt, pred):
    gt_w = gt.split()
    pred_w = pred.split()
    correct = sum(1 for a, b in zip(gt_w, pred_w) if a == b)
    return correct / max(len(gt_w), 1)

def wer(gt, pred):
    gt_words = set(gt.split())
    pred_words = set(pred.split())
    return len(gt_words - pred_words) / max(len(gt_words), 1)
