print("hello, this is python revision!")

# casting
a = str(12)
print(a, type(a))
a = float(12)
print(a, type(a))

# assigning multiple values
a,b,c = "A", "B", "C"
print(a)
print(b)
print(c)

# unpack a collection
fruits = ["apple", "mango", "banana"]
a,b,c = fruits
print(a)
print(b)
print(c)

# global variable
x = "apple"

def fruit():
    global x,y    # changed global variable using `global` keyword, and created `y` to treat local variable as global
    x = "strawberry"
    y = "pineapple"

fruit()
print(x)
print(y)

