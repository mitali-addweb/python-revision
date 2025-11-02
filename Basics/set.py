# Sets are used to store multiple items in a single variable.
# Set items are unchangeable, but you can remove items and add new items.
# unordered

s1 = {'apple', 'pineapple', 'mango'}
print(s1)

# Once a set is created, you cannot change its items, but you can add new items.

s1.add('orange')
print(s1)

s1.remove('orange')
print(s1)