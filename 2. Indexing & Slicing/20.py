# Create a 1D array and swap the 3rd and 7th elements.

import numpy as np

a = np.arange(9)
a[2] , a[7] = a[7], a[2]

print(a)

