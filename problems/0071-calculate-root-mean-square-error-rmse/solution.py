import numpy as np

def rmse(y_true, y_pred):
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)

    if (y_true.shape != y_pred.shape) or (y_true.size == 0):
        raise ValueError("Shapes of y_true and y_pred must match")

    rmse_res = np.sqrt(np.sum((y_pred - y_true) ** 2) / (y_true.size))

    return round(rmse_res, 3)
