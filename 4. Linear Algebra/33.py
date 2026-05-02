# Create two arrays and find their common values (Intersection).

import numpy as np

arr1 = np.array([10, 20, 30, 40, 50])
arr2 = np.array([30, 40, 50, 60, 70])

common_values = np.intersect1d(arr1,arr2)

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Intersection:", common_values)

