import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

# addition
print("Addition:")
print(A + B)

# subtraction
print("Subtraction:")
print(A - B)

# multipication
print("multipication:")
print(A @ B)

# transpose
print("Transpose:")
print(A.T)

# identity matrix
print("Identity matrix:")
print(np.eye(2))

# inversing matrix
print("Inverse of A:")
print(np.linalg.inv(A))