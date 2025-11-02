import numpy as np

a = np.array([1,2,3])
print(a)

b = a
print(b)
b[0] = 12
print(a)


b = a.view()
b[1] = 23
print(a)

c = a.copy()
c[2] = 34
print(a)