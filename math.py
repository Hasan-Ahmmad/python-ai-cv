import numpy as np

# vector addition

A = np.array([2,3,4])

B = np.array([1,1,1])

C = A + B

print(C)


# vector substraction

D = B - A

print(D)


# vector norm

l1 = np.linalg.norm(A, ord=1)
l2 = np.linalg.norm(A, ord=2)

print("L1 form:", l1)
print("L2 form:", l2)


# dot product

print("dot product ", np.dot(A, B))


# cosine similarity

cs = np.dot(A, B)/l1*l2
print("cosine similarity:", cs)


# cross product

print("Cross product:", np.cross(A,B))