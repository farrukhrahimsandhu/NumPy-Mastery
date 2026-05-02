# Subtract the mean of each row of a matrix from each element in that row (Standardization - vital for Week 7 ML).

import numpy as np

a = np.random.randint(50,100,16).reshape(4,4)
print(f"Matrix:\n{a}","\n")
b = np.mean(a,axis=1)
print(f"Mean of each row:\n{b}","\n")
print(f"Subtract of Mean of each row from Each element of Matrix:\n{a-b}")

