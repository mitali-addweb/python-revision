print("This is string example")

print('Hello my name is "Mitali"')

# string as array
a = "Hello"
print(a[2])

# loop through character
for x in a:
    print(x)

# length of string
print(len(a))

# Check String
b = "Mango is my fav fruit"
print("is" in b)
print("is" not in b)

# slicing
c = "Hello World"
print(c[1:3])
print(c[:4])
print(c[2:])
print(c[-4:-1])

# modifying strings
d = " HeLLo WOrld!! "
print(d.upper())
print(d.lower())
print(d.strip())
print(d.replace('H','J'))
print(d.split(","))

# format string
age = 21
txt = 'My name is mitali. I am ',age,'year old'
print(txt)
txt = f"My name is mitali. I am {age} year old"
print(txt)

