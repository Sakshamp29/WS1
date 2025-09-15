import numpy as np

print("=== Question 1: Array Creation ===")
# 1.1 Create a 1D array of integers from 5 to 25
array_1d = np.arange(5, 26)
print("1D Array:", array_1d)

# 1.2 Create a 2D array with shape (3, 4), random integers between 10 and 50
array_2d = np.random.randint(10, 51, size=(3, 4))
print("\n2D Array:\n", array_2d)

print("\n=== Question 2: Array Attributes ===")
print("1D Array Shape:", array_1d.shape)
print("1D Array Size:", array_1d.size)
print("1D Array Data Type:", array_1d.dtype)

print("\n2D Array Shape:", array_2d.shape)
print("2D Array Size:", array_2d.size)
print("2D Array Data Type:", array_2d.dtype)

print("\n=== Question 3: Array Operations ===")
array1 = np.array([2, 4, 6, 8, 10])
array2 = np.array([1, 3, 5, 7, 9])
print("Addition:", array1 + array2)
print("Subtraction:", array1 - array2)
print("Element-wise Multiplication:", array1 * array2)
print("Element-wise Division:", array1 / array2)

print("\n=== Question 4: Broadcasting ===")
array_2d_broadcast = np.arange(1, 10).reshape(3, 3)
result_broadcast = array_2d_broadcast * 5
print("Original 2D Array:\n", array_2d_broadcast)
print("After Broadcasting Multiply by 5:\n", result_broadcast)

print("\n=== Question 5: Slicing and Indexing ===")
array_4x4 = np.arange(10, 26).reshape(4, 4)
second_row = array_4x4[1, :]
last_column = array_4x4[:, -1]
print("Second Row:", second_row)
print("Last Column:", last_column)

array_4x4[0, :] = 0
print("Array after replacing first row with zeros:\n", array_4x4)

print("\n=== Question 6: Boolean Indexing ===")
array_random = np.random.randint(20, 41, size=10)
greater_than_30 = array_random[array_random > 30]
print("Random Array:", array_random)
print("Elements > 30:", greater_than_30)

print("\n=== Question 7: Reshaping ===")
array_1d_12 = np.arange(11, 23)
reshaped_array = array_1d_12.reshape(3, 4)
print("Reshaped 2D Array (3x4):\n", reshaped_array)

print("\n=== Question 8: Matrix Operations ===")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
matrix_mult = np.dot(A, B)
transpose_A = A.T
print("Matrix Multiplication (A x B):\n", matrix_mult)
print("Transpose of Matrix A:\n", transpose_A)

print("\n=== Question 9: Statistical Functions ===")
array_stats = np.random.randint(10, 61, size=15)
mean_val = np.mean(array_stats)
median_val = np.median(array_stats)
std_dev = np.std(array_stats)
print("Random Array for Statistics:", array_stats)
print("Mean:", mean_val)
print("Median:", median_val)
print("Standard Deviation:", std_dev)

print("\n=== Question 10: Linear Algebra ===")
matrix_A = np.array([[2, 1, 3],
                     [0, 5, 6],
                     [7, 8, 9]])
determinant = np.linalg.det(matrix_A)
inverse = np.linalg.inv(matrix_A)
eigenvalues, eigenvectors = np.linalg.eig(matrix_A)
print("Determinant of A:", determinant)
print("Inverse of A:\n", inverse)
print("Eigenvalues of A:", eigenvalues)
print("Eigenvectors of A:\n", eigenvectors)

print("\n=== Question 11: Robot Movement ===")
positions = np.array([[0, 0],
                      [2, 3],
                      [4, 7],
                      [7, 10],
                      [10, 15]])
euclidean_dist = np.linalg.norm(positions[-1] - positions[0])
stepwise_distances = np.linalg.norm(np.diff(positions, axis=0), axis=1)
total_distance = np.sum(stepwise_distances)
print("Euclidean Distance (start to end):", euclidean_dist)
print("Total Distance (step-by-step):", total_distance)
