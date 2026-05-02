# Create an array of 10 elements and extract the indices 2, 5, and 7.

import numpy as np

original = np.arange(10)

selected = original[[2,5,7]] # it is fancy indexing

print(f"Original: {original}\nSelected: {selected}")

