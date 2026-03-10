import numpy as np

v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

dot1 = np.dot(v1, v2)
dot2 = v1 @ v2    # same result but short method

print("v1:", v1)
print("v2:", v2)
print("Dot product using np.dot:", dot1)
print("Dot product using @:", dot2)