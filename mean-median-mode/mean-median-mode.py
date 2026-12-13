
def mean_median_mode(x: list) -> dict:

    n = len(x)

    if n == 0:
        raise ValueError("List cannot be empty")

    mean = sum(x) / n

    x.sort()

    if n % 2 == 0:
        median = (x[n//2 - 1] + x[n//2]) / 2
    else:
        median = x[n//2]

    frequency = {}

    for num in x:
        frequency[num] = frequency.get(num, 0) + 1

    max_freq = max(frequency.values())

    mode = float(min(
        num for num, count in frequency.items()
        if count == max_freq
    ))

    return {
        "mean": float(mean),
        "median": float(median),
        "mode": mode
    }
