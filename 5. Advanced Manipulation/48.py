# Use np.where to replace all values > 0.5 with 1 and others with 0 (Thresholding - used in Binary Classification).

import numpy as np

# 1. Create a random array (simulating probability scores from a model)
# np.random.rand returns values between 0 and 1
scores = np.random.rand(4,4)

# 2. Apply Thresholding
# Syntax: np.where(condition, value_if_true, value_if_false)
predictions = np.where(scores > 0.5, 1, 0)

print("Raw Scores: \n", scores)
print("\nPredictions (0 or 1): \n", predictions)

