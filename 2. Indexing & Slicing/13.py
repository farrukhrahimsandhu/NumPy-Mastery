# Create a 5x5 matrix and print the last column.
  
import numpy as np

a = np.arange(25).reshape(5,5)

a = a[:,4:]
print(a)
