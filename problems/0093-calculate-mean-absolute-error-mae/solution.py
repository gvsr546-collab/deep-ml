import numpy as np

def mae(y_true, y_pred):
    """
    Calculate Mean Absolute Error between two arrays.

    Parameters:
        y_true (numpy.ndarray): Array of true values
        y_pred (numpy.ndarray): Array of predicted values

    Returns:
        float: Mean Absolute Error
    """
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    y_true.flatten()
    y_pred.flatten()
    result = np.mean(np.abs(y_true - y_pred))
    return result