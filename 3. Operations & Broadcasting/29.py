# Normalize a 5x5 random matrix (subtract min, divide by max-min).

import numpy as np

a = np.random.randint(1,50,25).reshape(5,5)

arr_max = a.max()
arr_min = a.min()

normalized_arr = (a - arr_min) / (arr_max - arr_min)

print("Original Min/Max:", arr_min, "/", arr_max)
print("Normalized Min/Max:", normalized_arr.min(), "/", normalized_arr.max())
print("\nNormalized Matrix:\n", normalized_arr)

