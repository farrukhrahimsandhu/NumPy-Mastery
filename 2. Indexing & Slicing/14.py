# Create a 5x5 matrix and extract the 3x3 sub-matrix from the center.

import numpy as np

a = np.arange(25).reshape(5,5)
print(a,"\n")
a = a[1:-1,1:-1]
print(a)
