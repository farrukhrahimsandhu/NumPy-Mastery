# Multiply a 3x3 matrix by a 1x3 vector (Broadcasting check).

import numpy as np

a = np.arange(9).reshape(3,3)
b = np.arange(3).reshape(1,3)

sum = a+b

print(sum)

