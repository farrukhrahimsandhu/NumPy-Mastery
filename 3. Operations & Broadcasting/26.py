# Find the maximum value in each row of a 10x10 random matrix.

import numpy as np

a = np.random.randint(100,1000,100).reshape(10,10)

maximum = np.max(a)
print(f"Matrix is :\n{a}\n")
print(f"Maximum value is :{maximum}")

