# 📂 Section 4: Linear Algebra

This folder contains scripts 31 through 40 of my NumPy practice repository. The focus here is on the foundational vector and matrix mathematics that run under the hood of virtually all Machine Learning models. 

## 📝 File Index & Concept Breakdown

* **`31.py`**: Performing matrix multiplication (dot product) between matrices of compatible shapes (5x3 and 3x2).
* **`32.py`**: Transposing a matrix using `np.transpose()` to swap rows and columns.
* **`33.py`**: Utilizing set operations (`np.intersect1d`) to find common values between two distinct arrays.
* **`34.py`**: Using `np.setdiff1d` to extract elements present in one array but absent in another.
* **`35.py`**: Calculating the Euclidean distance between two vectors both manually and using `np.linalg.norm()` (the core math behind the KNN algorithm).
* **`36.py`**: Flattening a multi-dimensional matrix into a 1D array using `.flatten()`.
* **`37.py`**: Demonstrating the "Conservation of Elements" by reshaping a 100-element 1D array into various compatible 2D matrices (10x10, 2x50, 5x20).
* **`38.py`**: Generating a random vector and extracting its mean value.
* **`39.py`**: Geometric projection: Converting Cartesian coordinates (x, y) into Polar coordinates (radius, angle) using `np.hypot` and `np.arctan2`.
* **`40.py`**: **Capstone Simulation:** Generating a dummy feature dataset ($X$) and weight vector ($w$) to calculate predictions ($y = Xw$), simulating the forward pass of a linear model.

## 💡 Key Takeaways
* **Model Simulation:** Successfully simulated the foundational math of linear models by executing dot products between feature matrices and weight vectors.
* **Distance Metrics:** Mastered the calculation of Euclidean distance, a vital metric for clustering and classification algorithms.
* **Spatial Transformations:** Demonstrated the ability to mathematically project data from one coordinate system to another and freely reshape data structures to fit strict model input requirements.