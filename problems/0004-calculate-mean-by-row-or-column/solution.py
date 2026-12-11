import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    result = []
    matrix = np.array(matrix)
    if mode == "row":
        for i in range(matrix.shape[0]):
            result.append(np.mean(matrix[i]))
        return result
    else:
        for i in range(matrix.shape[1]):
            result.append(np.mean(matrix[:,i]))
        return result