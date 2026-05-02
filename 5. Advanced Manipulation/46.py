# Convert a PIL Image (or just a 3D random array) to grayscale (Weighted sum of channels).

import numpy as np

# 1. Create a "Dummy" Image (Height 100, Width 100, 3 Color Channels)
img = np.random.randint(0, 256, (100, 100, 3)).astype(float)

# 2. Define the weights for R, G, B
weights = np.array([0.299, 0.587, 0.114])

# 3. Convert to Grayscale
# We take the dot product of the last axis (channels) with the weights
grayscale = np.dot(img[...,:3], weights)

print("Original Shape:", img.shape)
print("Grayscale Shape:", grayscale.shape)

