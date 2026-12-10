import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    a = np.array(a)
    b = np.array(b)
    if a.shape[1] != b.size:
        return -1
    else:
        result = []
        for i in range(a.shape[0]):
            result.append(np.dot(a[i],b))
        return result

    