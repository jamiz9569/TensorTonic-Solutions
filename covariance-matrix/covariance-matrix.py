import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X = np.array(X)

    # Calculate mean of each feature
    mu = np.mean(X, axis=0)

    # Center the data
    X_c = X - mu

    # Calculate sample covariance matrix
    Sigma = (X_c.T @ X_c) / (X.shape[0] - 1)

    return Sigma