import numpy as np

def dummy_regressor(y_train, n_test, strategy='mean', constant=None, quantile=None):
    """
    Baseline regressor that predicts a constant value derived from y_train.

    Args:
        y_train: 1D array-like of training target values.
        n_test: number of test predictions to return (int >= 0).
        strategy: one of 'mean', 'median', 'quantile', 'constant'.
        constant: required when strategy='constant'.
        quantile: required when strategy='quantile', must be in [0, 1].

    Returns:
        List[float] of length n_test, all equal to the chosen summary value.
    """
    y_train = np.array(y_train)
    result = []
    if strategy == "mean":
        for i in range(n_test):
            result.append(np.mean(y_train))
        return result

    elif strategy == "median":
        for i in range(n_test):
            result.append(np.median(y_train))
        return result

    elif strategy == "quantile":
        if quantile is None or  not (0 <= quantile <= 1):
            raise ValueError("quantile must be in the range [0, 1)")
        else:
            for i in range(n_test):
                result.append(np.quantile(y_train,quantile))
            return result
    
    elif strategy == "constant":
        if constant is None:
            raise ValueError("Constant is None")
        else:
            for i in range(n_test):
                result.append(constant)
            return result


