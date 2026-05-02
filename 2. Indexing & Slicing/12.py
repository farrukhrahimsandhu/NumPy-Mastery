# Create a 5x5 matrix and print the first 2 rows.

import numpy as np

a = np.arange(25).reshape(5,5)

a = a[:2,]
print(a)

