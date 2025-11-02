# Tuple items are ordered, unchangeable, and allow duplicate values.
# Tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.

t1 = ("apple", "banana", "cherry")
print(t1)
print(len(t1))

t2 = ("apple",)
print(t2)

for item in t1:
    print(item)


# You can convert the tuple into a list, change the list, and convert the list back into a tuple.

l1 = list(t1)
l1.append("Blueberry")
t3 = tuple(l1)
print(t3)
print(type(t3))