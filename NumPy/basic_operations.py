import numpy as np

a = np.array([20, 30, 40, 50])
b = np.arange(1,5)

add = a + b
print(add)

sub = a - b
print(sub)

mul = a * b
print(mul)

div = a / b
print(div)

square = a**2
print(square)

print(a<30)

c = np.array([
    [1,2],
    [4,5]
])

d = np.array([
    [7,8],
    [10,11]
])

matrix_mul = c@d
print(matrix_mul)

print(a.sum())
print(a.min())
print(a.max())

print(c.sum(axis=0)) # sum of each column
print(c.min(axis=1)) # min of each row
print(c.cumsum(axis=1))  # cumulative sum along each row
