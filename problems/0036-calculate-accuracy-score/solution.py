import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    result= np.zeros(y_true.shape)
    result[y_true==y_pred] = 1
    count = 0
    for i in result:
        if i == 1:
            count = count + 1

    return count/len(result)
