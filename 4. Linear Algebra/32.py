# Find the Transpose of a 4x6 matrix.

import numpy as np

a = np.random.randint(1,50,24).reshape(4,6)

b = np.transpose(a)
print("Original Matrix:\n",a)

print("Transpose of Matrix:\n",b)

