# NumPy Mastery Repository

Welcome to my NumPy practice repository! This collection contains 50 distinct scripts carefully categorized to cover the fundamental to advanced concepts of NumPy. This repository serves as a foundational step toward building robust Data Science and Machine Learning pipelines.

## 📂 Repository Structure

The project is logically divided into 5 main directories, each containing 10 scripts that focus on a specific aspect of the NumPy library:

### 1. Array Creation & Initialization (`1. Array Creation & Initialization/`)
- **Focus:** Generating 1D, 2D, and 3D arrays, utilizing `np.arange`, `np.zeros`, `np.ones`, `np.linspace`, and `np.identity`.
- **Highlights:** Creating random image data arrays, simulating CNN padding, and generating checkerboard patterns.

### 2. Indexing & Slicing (`2. Indexing & Slicing/`)
- **Focus:** Navigating and extracting specific data points from matrices.
- **Highlights:** Fancy indexing, boolean masking (e.g., filtering out outliers), reversing matrices, and extracting core sub-matrices.

### 3. Operations & Broadcasting (`3. Operations & Broadcasting/`)
- **Focus:** Element-wise mathematics and operations across arrays of different shapes.
- **Highlights:** Row/column aggregations (`np.sum`, `np.mean`), data standardization, Min-Max normalization, and working with `np.argmax`.

### 4. Linear Algebra (`4. Linear Algebra/`)
- **Focus:** Vector and matrix math that powers under-the-hood model training.
- **Highlights:** Matrix multiplication (dot products), calculating Euclidean distances manually and via NumPy, and simulating forward passes with feature matrices and weight vectors.

### 5. Advanced Manipulation (`5. Advanced Manipulation/`)
- **Focus:** Complex data handling and real-world preprocessing tasks.
- **Highlights:** Implementing structured arrays, thresholding for binary classification (`np.where`), converting RGB arrays to grayscale for Computer Vision, and generating Time Series dates.

## 🚀 Key Skills Demonstrated
- **Vectorization:** Replacing slow explicit loops with fast, optimized C-level operations.
- **Data Preprocessing:** Standardizing, normalizing, and restructuring shapes (`reshape`, `flatten`) to meet the strict input requirements of algorithms.
- **Memory Management:** Modifying data types to optimize memory and using `.copy()` to protect original data.

## 🛠️ How to Run
Ensure you have NumPy installed in your environment:
```bash
pip install numpy