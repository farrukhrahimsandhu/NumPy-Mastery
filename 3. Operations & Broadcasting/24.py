# Calculate the sum of all elements in a 5x5 matrix.

import numpy as np

a = np.random.randint(1,100,25).reshape(5,5)

sum = np.sum(a)

print(a)
print(sum)

