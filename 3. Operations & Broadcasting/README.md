# 📂 Section 3: Operations & Broadcasting

This folder contains scripts 21 through 30 of my NumPy practice repository. The focus here is on applying mathematical operations across entire arrays efficiently without explicit `for` loops. These concepts—especially broadcasting and statistical aggregations—are the core engines behind how Machine Learning models process large datasets.

## 📝 File Index & Concept Breakdown

* **`21.py`**: Adding a scalar value to every element of a 3x3 matrix.
* **`22.py`**: Demonstrating NumPy's Broadcasting rules by adding a 1x3 vector to a 3x3 matrix seamlessly.
* **`23.py`**: **Standardization:** Subtracting the mean of each row from its elements (a critical data preprocessing step for ML algorithms).
* **`24.py`**: Calculating the global sum of all elements within a 5x5 matrix.
* **`25.py`**: Calculating column-wise sums utilizing the `axis=0` parameter.
* **`26.py`**: Finding the maximum global value within a randomly generated 10x10 matrix.
* **`27.py`**: Utilizing `np.argmax()` to locate the index of the maximum value (fundamental for interpreting output probabilities in classification models).
* **`28.py`**: Safe type casting—converting float arrays to integer arrays using `.round()` and `.astype(int)` to minimize data loss.
* **`29.py`**: **Min-Max Normalization:** Scaling a matrix to a specific range using `(data - min) / (max - min)`.
* **`30.py`**: Performing element-wise multiplication (`*`) between two 3x3 matrices.

## 💡 Key Takeaways
* **Broadcasting:** Mastered the ability to perform operations between arrays of different shapes, saving memory and processing time.
* **Data Preprocessing:** Hand-coded essential ML data preparation techniques like Standardization and Min-Max Normalization.
* **Aggregation & Axes:** Solidified the understanding of how to collapse data structures along specific axes (`axis=0` for columns, `axis=1` for rows) to extract meaningful statistics.