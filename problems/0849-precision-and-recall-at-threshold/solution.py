import numpy as np

def precision_recall_at_threshold(y_true, y_scores, threshold):
    """
    Compute precision and recall at a given decision threshold.

    Args:
        y_true: list/array of true binary labels (0 or 1)
        y_scores: list/array of predicted scores in [0, 1]
        threshold: float, classification threshold (predict positive if score >= threshold)

    Returns:
        [precision, recall] as a list of two floats rounded to 4 decimals.
    """
    y_true = np.array(y_true)
    y_scores =np.array(y_scores)
    y_scores[y_scores >= threshold] = 1
    y_scores[y_scores < threshold] = 0
    TP = 0
    TN = 0
    FP = 0
    FN = 0

    for i in range(len(y_scores)):
        if y_true[i] == 1 and y_scores[i] ==1:
            TP = TP + 1
        elif y_true[i] == 1 and y_scores[i] == 0:
            FN = FN + 1
        elif y_true[i] == 0 and y_scores[i] ==1:
            FP = FP + 1
        elif y_true[i] == 0 and y_scores[i] == 0:
            TN = TN + 1
    
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0.0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0.0
    
    return [round(precision, 4), round(recall, 4)]
