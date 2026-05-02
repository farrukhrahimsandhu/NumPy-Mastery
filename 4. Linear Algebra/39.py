# Create a random 10x2 matrix representing 10 Cartesian coordinates (x, y) and convert them to polar coordinates.

import numpy as np

cartesian = np.random.random((10,2))

# 2. Separate X and Y for clarity
x = cartesian[:, 0]
y = cartesian[:, 1]

r = np.hypot(x, y)

theta = np.arctan2(y, x)

print("   Radius (r)      Angle (theta)")
print(np.column_stack((r, theta)))



"""


Here is the line-by-line explanation of your code:

**1. `import numpy as np**`

* Imports the NumPy library. `as np` is the standard alias (shortcut) so you don't have to type "numpy" repeatedly.

**2. `cartesian = np.random.random((10,2))**`

* **`np.random.random`**: Generates random floats between `0.0` and `1.0`.
* **`(10, 2)`**: Specifies the shape. You are creating a matrix with **10 rows** (points) and **2 columns** (representing x and y).
* **Result:** A 10x2 matrix of random coordinates.

**3. `x = cartesian[:, 0]**`

* Uses **slicing** to grab data.
* **`:`** means "all rows".
* **`0`** means "index 0" (the first column).
* **Action:** Extracts the entire first column (all x-values) into a variable named `x`.

**4. `y = cartesian[:, 1]**`

* Similar to the line above, but selects column **`1`** (the second column).
* **Action:** Extracts all y-values into a variable named `y`.

**5. `r = np.hypot(x, y)**`

* **Math:** Calculates the hypotenuse: .
* **Context:** This computes the **radius ()**, which is the distance from the origin (0,0) to the point.
* **Why `hypot`?** It is faster and safer (prevents overflow errors) than writing `sqrt(x**2 + y**2)` manually.

**6. `theta = np.arctan2(y, x)**`

* **Math:** Calculates the angle: .
* **Context:** This computes the **angle ()** in radians.
* **Why `arctan2`?** A standard `arctan` function can't tell the difference between quadrants (e.g., it treats  the same as ). `arctan2` looks at the signs of both inputs to give the correct angle over a full 360-degree circle ( to ).

**7. `print("   Radius (r)      Angle (theta)")**`

* Simply prints a text header to make the output readable.

**8. `print(np.column_stack((r, theta)))**`

* **`np.column_stack`**: Takes the 1D array `r` and the 1D array `theta` and glues them together side-by-side as columns.
* **Action:** Reconstructs a 10x2 matrix where column 0 is the radius and column 1 is the angle, and prints it.


"""