# Generate a random 3x3x3 array with values between 0 and 1 (simulating a small color image).

import numpy as np

a = np.linspace(0,1,27).reshape(3,3,3)

print(a)

