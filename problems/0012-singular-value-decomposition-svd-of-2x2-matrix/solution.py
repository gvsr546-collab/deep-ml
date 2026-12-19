import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:

    A = np.array(A, dtype=float)

    # Step 1: Calculate A transpose A
    ATA = A.T @ A

    # Step 2: Calculate eigenvalues and eigenvectors
    eig_values, eig_vectors = np.linalg.eigh(ATA)

    # Step 3: Sort eigenvalues in descending order
    idx = np.argsort(eig_values)[::-1]

    eig_values = eig_values[idx]
    eig_vectors = eig_vectors[:, idx]

    # Step 4: Calculate singular values
    S = np.sqrt(np.maximum(eig_values, 0))

    # Step 5: V contains the eigenvectors
    V = eig_vectors

    # Step 6: Calculate U
    U = np.zeros((2, 2))

    for i in range(2):
        if S[i] > 1e-12:
            U[:, i] = A @ V[:, i] / S[i]

    # Handle the zero singular value case
    if S[1] <= 1e-12:
        U[:, 1] = [-U[1, 0], U[0, 0]]

    Vt = V.T

    return U, S, Vt