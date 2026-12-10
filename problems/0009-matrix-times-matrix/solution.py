import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    a = np.array(a)
    b = np.array(b)
    if a.shape[1] != b.shape[0]:
        return -1
    
    else:
        c = np.zeros([a.shape[0],b.shape[1]])
        for i in range(a.shape[0]):
            for j in range(b.shape[1]):
                c[i,j] = np.dot(a[i],b[:,j])
        return c