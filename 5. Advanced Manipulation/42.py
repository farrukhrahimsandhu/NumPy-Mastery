# Create a structured array with columns "name" and "age" (Intro to structured data).

import numpy as np

import numpy as np

# 1. Define the structure (Schema)
# Format: List of tuples -> (Name, Type)
# 'U10' = Unicode string of max length 10
# 'i4'  = 32-bit Integer
dtype = [('name', 'U10'), ('age', 'i4')]

# 2. Create the data
data = [('Alice', 25), ('Bob', 30), ('Charlie', 35), ('John', 40)]

# 3. Create the structured array
structured_arr = np.array(data, dtype=dtype)

print("Full Array:\n", structured_arr)
print("\nAccess by Column 'name':", structured_arr['name'])
print("Access by Row 0:", structured_arr[0])