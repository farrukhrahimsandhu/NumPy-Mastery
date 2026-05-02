# Create a read-only array (simulate immutable data).

import numpy as np

# 1. Create a standard array
a = np.zeros(10)

# 2. Make it Read-Only
# This locks the memory buffer so it cannot be modified
a.flags.writeable = False

# 3. Try to modify it (This will crash!)
try:
    a[0] = 1
except ValueError as e:
    print("Error caught:", e)