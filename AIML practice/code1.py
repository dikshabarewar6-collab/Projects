
import numpy as np
arr = np.array([1, 2, 3, 4,])

print(arr)
print(type(arr))
# 1D array
a = np.array([10, 20, 30, 40])

# 2D array
b = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print("1D:", a)
print("2D:\n", b)
print("Shape of a:", a.shape)
print("Shape of b:", b.shape)

# Basic operations
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

print("x =", x)
print("y =", y)

print("x + y =", x + y)        # element-wise addition
print("x * y =", x * y)        # element-wise multiplication
print("x squared =", x ** 2)   # each element ka square
print("Sum of x =", np.sum(x))
print("Mean of y =", np.mean(y))