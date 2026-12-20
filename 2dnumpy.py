import numpy as np

# 1. Creating a 2D Array
a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])
print("Original Array:")
print(a)

# 2. Finding Dimensions, Shape and Size
print("Dimensions:", a.ndim)
print("Shape:", a.shape)
print("Size:", a.size)

# 3. Accessing Array Elements
print("Element at [0,1]:", a[0,1])
print("First Row:", a[0])
print("Second Column:", a[:,1])

# 4. Array Slicing
print("First Two Rows:")
print(a[0:2, :])

print("First Two Columns:")
print(a[:, 0:2])

# 5. Reshaping an Array
b = np.arange(1, 10)
print("Original 1D Array:")
print(b)
print("Reshaped 2D Array:")
print(b.reshape(3,3))

# 6. Transpose of an Array
print("Transpose:")
print(a.T)

# 7. Arithmetic Operations
print("Addition:")
print(a + 5)

print("Subtraction:")
print(a - 5)

print("Multiplication:")
print(a * 2)

print("Division:")
print(a / 10)

# 8. Built-in Mathematical Functions
print("Sum:", np.sum(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print("Mean:", np.mean(a))

# 9. Row-wise and Column-wise Operations
print("Row-wise Sum:", np.sum(a, axis=1))
print("Column-wise Sum:", np.sum(a, axis=0))

# 10. Creating Special Arrays
print("Zeros Array:")
print(np.zeros((2,2)))

print("Ones Array:")
print(np.ones((2,2)))

print("Identity Matrix:")
print(np.eye(3))

# 11. Flattening a 2D Array
print("Flattened Array:")
print(a.flatten())
