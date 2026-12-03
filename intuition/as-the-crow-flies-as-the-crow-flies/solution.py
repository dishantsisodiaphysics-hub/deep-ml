import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    d = 0
    for j in range(len(a)):
        c = b[j] - a[j]
        #d = d + np.abs(c)
        d = d + c**2
    return np.sqrt(d)
    pass
