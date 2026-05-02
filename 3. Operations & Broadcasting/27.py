# Find the index of the maximum value in a 1D array (argmax - used in classification output in Week 14).

import numpy as np

a = np.random.randint(1,50,10)
b = np.argmax(a)
print(f"Matrix is: \n{a}")
print(f"Index of maximum value is: {b}")

