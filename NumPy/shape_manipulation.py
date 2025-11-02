import numpy as np

a = np.array([
    [1,2,3,4],
    [4,5,6,3],
    [7,8,9,5]
])

print(a)

a = a.ravel()
print(a)

a = a.reshape(6, 2)
print(a)

a = a.T
print(a)

a.resize()
print(a)