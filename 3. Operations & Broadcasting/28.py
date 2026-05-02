# Convert a float array to an integer array.

import numpy as np

a = np.linspace(1,50,10).reshape(2,5)
print(f"Data type before: {a.dtype}")   # 'dtype' is used to check datatype
b = a.round().astype(int)                       #where  'astype()' is used to convert data type
print(f"After conversion: {b.dtype}")  # 'round()' is used to round off the values to avoid to much data loss

