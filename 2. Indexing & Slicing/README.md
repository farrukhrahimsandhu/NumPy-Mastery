# 📂 Section 2: Indexing & Slicing

This folder contains scripts 11 through 20 of my NumPy practice repository. The focus here shifts from creating data to precisely extracting, filtering, and manipulating specific data points within matrices. These techniques are essential for feature engineering and dataset cleaning in Machine Learning.

## 📝 File Index & Concept Breakdown

* **`11.py`**: Utilizing "fancy indexing" to extract specific, non-contiguous elements via index lists.
* **`12.py`**: Dimensional slicing to isolate specific rows (e.g., extracting the first 2 rows of a matrix).
* **`13.py`**: Dimensional slicing to extract specific columns (e.g., isolating the last column).
* **`14.py`**: Advanced 2D slicing to extract a centered 3x3 sub-matrix from a larger 5x5 grid.
* **`15.py`**: Reversing the elements of a 1D array using negative stepping (`[::-1]`).
* **`16.py`**: Applying negative stepping to reverse the row order of a 2D matrix.
* **`17.py`**: Using sequence stepping to extract specific patterns, such as isolating odd numbers.
* **`18.py`**: Implementing boolean masking to conditionally replace values, combined with `np.copy()` to preserve the original dataset.
* **`19.py`**: Applying multi-condition boolean logic (`&`) to filter data points within a specific range.
* **`20.py`**: Performing in-place element swapping using Pythonic tuple unpacking.

## 💡 Key Takeaways
* **Precision Extraction:** Mastered dimensional slicing to isolate specific features, rows, or target columns from larger datasets.
* **Conditional Filtering:** Successfully applied boolean masking to filter and replace data based on mathematical conditions—a critical step for handling outliers.
* **Data Integrity:** Practiced the use of `.copy()` to ensure source data remains immutable during preprocessing experiments.