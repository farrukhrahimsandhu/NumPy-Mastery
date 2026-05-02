# Extract elements from a 4x4 array that are greater than 5 and less than 10.

import numpy as np

a = np.arange(16).reshape(4,4)

a = a[((a>5) & (a<10))]
print(a)

