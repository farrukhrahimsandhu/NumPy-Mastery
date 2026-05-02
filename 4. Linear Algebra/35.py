# Calculate the Euclidean distance between two vectors (vectors are 1D arrays).

import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Step 1: Subtract, Square, Sum
squared_diff = np.sum((a - b)**2) 

# Step 2: Square Root
distance = np.sqrt(squared_diff)

print("Distance (Manual):", distance)

# 'norm' calculates the length of the vector difference
dist_numpy = np.linalg.norm(a - b)

print("Distance (NumPy):", dist_numpy)

