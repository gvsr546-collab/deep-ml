import numpy as np

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places
    """
    # Your code here
    TP = 0
    FP = 0
    TN = 0
    FN = 0
    
    for i in range(len(y_true)):
        if (y_true[i] == 1 and y_pred[i] == 1):
            TP= TP + 1
        elif (y_true[i] == 1 and y_pred[i] == 0):
            FN = FN + 1
        elif(y_true[i] == 0 and y_pred[i] == 1):
            FP = FP + 1
        elif(y_true[i] == 0 and y_pred[i] == 0):
            TN = TN + 1

    P = (TP/(TP+FP))
    R = (TP/(TP+FN))
    
    if ((beta ** 2)*P + R) == 0:
        return 0

    else:
        return np.round( (1+(beta)**2)*((P*R)/((beta ** 2)*P + R))  ,3)

