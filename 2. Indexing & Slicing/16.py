# Create a 2D array and reverse the order of rows.

import numpy as np

a = np.arange(9).reshape(3,3)
a = a[::-1]

print(a)

