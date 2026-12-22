
from collections import Counter
import numpy as np

def confusion_matrix(data):
    # Implement the function here
    # Your code here
    data = np.array(data)
    y_true  = data[:,0]
    y_pred = data[:,1]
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
    
    return [[TP, FN], [FP, TN]]

    
