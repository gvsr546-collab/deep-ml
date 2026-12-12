import numpy as np

def to_categorical(x, n_col=None):
    x= np.array(x)
    if n_col == None:
        n_col = np.max(x) + 1
    result = np.zeros([len(x), n_col])
    for i in range(len(x)):
        result[i,x[i]] = 1
    
    return result