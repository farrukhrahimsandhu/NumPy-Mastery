# Create two arrays and find elements in the first that are not in the second (Difference).

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50])
arr2 = np.array([30, 40, 50, 60, 70])

diff_values = np.setdiff1d(arr1,arr2)

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Difference:", diff_values)
