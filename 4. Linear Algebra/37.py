# Reshape a 1D array of 100 elements into a 10x10, then into 2x50, then 5x20.

import numpy as np

a = np.random.randint(1,120,100)

print("1D array:\n",a)
print(f"10x10 Matrix:\n",a.reshape(10,10))
print(f"2x50 Matrix:\n",a.reshape(2,50))
print(f"5x20 Matrix:\n",a.reshape(5,20))

