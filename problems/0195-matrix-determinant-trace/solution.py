import numpy as np
def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    matrix = np.array(matrix)
    trace = 0
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if(i==j):
                trace = trace + matrix[i,j]

    result = [np.linalg.det(matrix),trace]
    return result