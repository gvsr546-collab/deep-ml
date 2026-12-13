import numpy as np

def pairwise_cosine_similarity(x):
    x = np.array(x)
    result = np.zeros((x.shape[0], x.shape[0]))

    for i in range(x.shape[0]):
        for j in range(x.shape[0]):
            norm_i = np.linalg.norm(x[i])
            norm_j = np.linalg.norm(x[j])

            if norm_i == 0 or norm_j == 0:
                result[i, j] = 0.0
            else:
                result[i, j] = np.dot(x[i], x[j]) / (norm_i * norm_j)

    return result.tolist()