# Multiply two 3x3 matrices using element-wise multiplication.

import numpy as np

a = np.random.randint(1,50,9).reshape(3,3)
b = np.random.randint(50,100,9).reshape(3,3)

c = a*b     # '*' is used for element wise multiplication in matrix.

print(f"Matrix a:\n{a}\nMatrix b:\n{b}")
print(f"Multiply of a*b:\n{c}")

