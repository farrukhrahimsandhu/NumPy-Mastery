# Flatten a 3x3 matrix into a 1D array.

import numpy as np

a = np.arange(15).reshape(3,5)

b = a.flatten()

print("Original Matrix:\n",a)
print("Flatten array: ",b)

