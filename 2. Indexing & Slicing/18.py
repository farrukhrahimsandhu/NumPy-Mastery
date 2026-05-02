# Replace all odd numbers in an array with -1 (without changing the original array).

import numpy as np

a = np.arange(21).reshape(3,7)
b = np.copy(a)
b[b%2==1] = -1
print(f"Original: \n{a}")
print(f"\nCopy: \n{b}")

