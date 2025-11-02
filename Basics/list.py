# List items are ordered, changeable, and allow duplicate values
# If you add new items to a list, the new items will be placed at the end of the list.
# The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.

l1 = ["apple", "banana", "mango", "apple", "strawberry"]
print(l1)
print(len(l1))
print(type(l1))

# change
l1[1] = "pineapple"
print(l1)
l1[1:4] = ["cherry"]
print(l1)
l1[1:4] = ["Orange", "Papaya"]
print(l1)

#insert
l1.insert(3, "watermelon")
print(l1)

#append  : allows to add one item
l1.append("Kiwi")
print(l1)

#extend list : append another list element to current list
l2 = ["a", "b"]
l1.extend(l2)
print(l1)

#remove
l1.remove("a")
print(l1)

#pop : remove from specified index
l1.pop(1)
print(l1)

#del : delete complete list

#clear : empty the list but list still exist


#loop through list
for item in l1:
    print(item)

#loop through index number ( use range() and len() )
for i in range(len(l1)):
    print(l1[i])

#copy list
l3 = l1.copy()
print(l3)

