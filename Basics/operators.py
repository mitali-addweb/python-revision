# arithmetic 
a = 10
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)

# assignment
a+=b
print(a)
a-=b
print(a)
a*=b
print(a)
a/=b
print(a)
a//=b
print(a)
a**=b
print(a)

# comparison
print(a>b)
print(a<b)
print(a==b)
print(a>=b)
print(a<=b)
print(a!=b)

# logical
print(a>b and b<a)
print(a>b or b<a)
print(not(a>b and b<a))

# identity : It will check that the varibles or object are from same memory address
"""
    is - Checks if both variables point to the same object in memory
    == - Checks if the values of both variables are equal
"""
a = 10
b = 5
c = a
print(a is b)
print(a is c)
print(a is not b)

# membership : used to test if a sequence is presented in an object, also work with strings
a = "Hello World"
print("H" in a)
print("b" not in a)