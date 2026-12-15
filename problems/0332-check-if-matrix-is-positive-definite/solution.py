import numpy as np

def check_positive_definite(matrix: list) -> dict:
    """
    Check if a matrix is positive definite and compute its eigenvalues.
    
    Args:
        matrix: A 2D list representing a square matrix
        
    Returns:
        dict with 'is_positive_definite' (bool) and 'eigenvalues' (list of floats sorted ascending)
    """
    result = {}
    matrix = np.array(matrix)
    eigen_values = np.round(
    np.sort(np.real(np.linalg.eigvals(matrix))),
    4
    ).tolist()
    if (np.transpose(matrix) == matrix).all() and min(eigen_values) > 0:
        ipd = True
    else:
        ipd = False
    
    
    result["is_positive_definite"] = ipd
    result["eigenvalues"] = eigen_values
    return result
