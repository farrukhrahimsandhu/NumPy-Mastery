# Perform a Matrix Multiplication (Dot Product) of a 5x3 matrix and a 3x2 matrix.

import numpy as np

a = np.random.randint(1,50,15).reshape(5,3)
b = np.random.randint(50,100,6).reshape(3,2)

result = np.dot(a,b)

print(result)

