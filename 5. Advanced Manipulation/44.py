# Check if two arrays are equal element-wise.

import numpy as np

# 1. Create two arrays
a = np.array([1, 2, 3, 4])
b = np.array([1, 2, 5, 4])

# 2. Check element-wise equality
comparison = (a == b)

print("Array A:", a)
print("Array B:", b)
print("Equal? :", comparison)