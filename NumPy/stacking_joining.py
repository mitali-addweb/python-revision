import numpy as np

a = np.array([
    [1,2],
    [3,4]
])

b = np.array([
    [5,6],
    [7,8]
])

vertical = np.vstack((a,b))
print(vertical)

horizontal = np.hstack((a,b))
print(horizontal)

a = np.array([1,2,3])
b = np.array([4,5,6])

column_stack = np.column_stack((a,b))
print(column_stack)