# Sort a random 10x2 matrix by the 2nd column.

import numpy as np

# 1. Generate Data
# Create a 10x2 matrix with random integers between 0 and 99
arr = np.random.randint(0, 100, (10, 2))
print("Original:\n", arr)

# 2. Determine Sort Order
# Extract the 2nd column (index 1) and get the row indices that would sort it
# argsort() returns the row numbers (e.g., [3, 1, 0...]) ordered by value
sorted_indices = arr[:, 1].argsort()

# 3. Apply Sort
# Reorder the rows of the original matrix using the sorted indices
# This moves the whole row (x, y) to its new sorted position
sorted_arr = arr[sorted_indices]

print("\nSorted by 2nd Column:\n", sorted_arr)