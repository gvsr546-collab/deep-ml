import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    

    data = np.array(data)
    standardized_data =np.zeros(data.shape)
    for i in range(data.shape[1]):
        standardized_data[:,i] = (data[:,i] - np.mean(data[:,i])) / np.std(data[:,i])

    normalized_data = np.zeros(data.shape)

    for i in range(data.shape[1]):
        normalized_data[:,i] = (data[:,i] - np.min(data[:,i]))/(np.max(data[:,i] - np.min(data[:,i])))

    
    
    
    return standardized_data, normalized_data