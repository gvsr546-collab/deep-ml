import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:

    pred = (X @ w)
    n,d = X.shape
    return ((1/n) * np.sum((y_true - pred)**2)) + ((alpha) * np.sum(w ** 2))
