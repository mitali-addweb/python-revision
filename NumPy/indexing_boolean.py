import numpy as np

a = np.arange(12).reshape(3,4)
print(a)

b = a>5

print(b)

print(a[b])

b1 = np.array([False, True, True])

print(a[b1, :])
