# Create a 3x3 matrix and "pad" it with zeros to make it 5x5 (CNN Padding logic).

import numpy as np

# 1. Create a 3x3 matrix of ones
matrix = np.ones((3, 3))

# 2. Pad with zeros
# ((1, 1), (1, 1)) means:
#   - (1 row top, 1 row bottom)
#   - (1 col left, 1 col right)
# mode='constant' fills with a constant value (default is 0)
padded_matrix = np.pad(matrix, pad_width=((1, 1), (1, 1)), mode='constant', constant_values=0)

# Short method of doing the same work for adding equal number of rows and columns(on top,bottom,left,right)
padded = np.pad(matrix, pad_width=1, mode='constant', constant_values=0)

print("Original (3x3):\n", matrix)
print("\nPadded (5x5):\n", padded_matrix)

