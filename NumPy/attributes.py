import numpy as np

a = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

# the number of axes (dimensions) of the array.
print(a.ndim)

# shows the number of rows and columns in the array.
print(a.shape)

# the total number of elements of the array. 
print(a.size)

# Tells what type of data the array holds
print(a.dtype)

# Shows how many bytes each element takes in memory
print(a.itemsize)

