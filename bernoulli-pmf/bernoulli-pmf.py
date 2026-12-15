
import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    pmf = np.where(np.array(x) == 0, 1 - p, p)

    mean = float(p)
    variance = float(p * (1 - p))

    return {
        "pmf": pmf,
        "mean": mean,
        "variance": variance
    }
 