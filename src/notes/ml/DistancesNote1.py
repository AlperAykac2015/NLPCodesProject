import numpy as np


def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))


a = np.array([1, 1, 5, 6, 7, 8])
b = np.array([2, 2, 3, 6, 4, 6])


dist = euclidean_distance(a, b)
print(dist)


from scipy.spatial.distance import euclidean


dist = euclidean(a, b)
print(dist)


def manhattan_distance(a, b):
    return np.sum(np.abs(a - b))


a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

mdist = manhattan_distance(a, b)
print(mdist)

from scipy.spatial.distance import cityblock

mdist = cityblock(a, b)
print(mdist)

from scipy.spatial.distance import hamming

a = np.array([1, 0, 0, 1])
b = np.array([1, 1, 0, 0])

hdist = hamming(a, b)
print(hdist)



import numpy as np
from scipy.spatial.distance import pdist, cdist


points = np.array([[1, 2], [1, 3], [3, 1], [4, 2], [2, 3]])


result = cdist(points, points, metric='euclidean')
print(result)


print('-' *20)


result = pdist(points, metric='euclidean')
print(result)


