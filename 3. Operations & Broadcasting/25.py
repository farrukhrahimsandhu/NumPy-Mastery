# Calculate the sum of each column in a 5x5 matrix.

import numpy as np

a = np.random.randint(1,50,25).reshape(5,5)

sum = np.sum(a,axis=0)  # In numpy, axis=0  represents column

print(a)
print("\nColumn wise sum\n",sum)

