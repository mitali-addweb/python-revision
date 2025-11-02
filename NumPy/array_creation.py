import numpy as np

b = np.array([
    [1,2,3],
    [4,5,6]], dtype = complex)

print(b)

c = np.zeros([2,3])
d = np.ones([2,2])
print(c)
print(d)

e = np.empty([2,4])
print(e)

f = np.arange(5,10,2)
print(f)

g = np.linspace(2,30,10)
print(g)