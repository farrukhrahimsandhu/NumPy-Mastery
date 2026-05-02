# Create a random array and replace the maximum value with 0.

import numpy as np

a = np.random.randint(1,20,8)
print(a)
a[a == a.max()] = 0
print()


"""

Explanation
1. arr.max(): Finds the largest number (50).

2. arr == 50: Creates a boolean mask [False, True, False, True, False].

3. arr[...] = 0: Assigns 0 to every location that was True.

"""