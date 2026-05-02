# Generate a random matrix and count how many values are within one Standard Deviation of the mean.

import numpy as np

# 1. Generate a random matrix (e.g., 100x100)
# Tip: Use np.random.randn() for a normal distribution
data = np.random.randn(18,20)

# 2. Calculate Mean and Standard Deviation
# Tip: Use .mean() and .std()
mean_val = data.mean()
std_dev = data.std()


# The long way (2 conditions)
lower_limit = mean_val - std_dev
upper_limit = mean_val + std_dev

condition = (data > lower_limit) & (data < upper_limit)


# 3. Define the condition
# We want values > (mean - std) AND values < (mean + std)
# Tip: Use np.abs(data - mean) < std for a shortcut
condition = np.abs(data - mean_val) < std_dev

# 4. Count the values that satisfy the condition
# Tip: np.sum() on a boolean array counts the True values
count = np.sum(condition)

# 5. Output the result
print(f"Total values: {data.size}")
print(f"Values within 1 SD: {count}")
print(f"Percentage: {count / data.size * 100}%")