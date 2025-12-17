import numpy as np


def hedge_ratio(x, y):
    x = np.array(x)
    y = np.array(y)
    beta = np.polyfit(x, y, 1)[0]
    return beta
