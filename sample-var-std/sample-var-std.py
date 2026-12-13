import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    
    n = len(x)

    mean = sum(x) / n

    variance = sum((num - mean)**2 for num in x) / (n - 1)

    standard_deviation= variance**(1/2)

    return { "variance": variance, "standard_deviation": standard_deviation }