# Generate a "dummy" dataset: X is a 100x3 matrix (features), and weights w is a 3x1 vector. Calculate y = Xw.

import numpy as np

# 1. Generate X (Features): 100 samples, 3 features each
# Using randn for "standard normal" distribution (mean 0, variance 1)
X = np.random.randn(100, 3)

# 2. Generate w (Weights): 3 weights, 1 for each feature
w = np.random.randn(3, 1)

# 3. Calculate y (Predictions)
# Use the @ operator for matrix multiplication (dot product)
y = np.dot(X, w)   # Equivalent to np.dot(X, w)

print("Shape of X:", X.shape)
print("Shape of w:", w.shape)
print("Shape of y:", y.shape)

