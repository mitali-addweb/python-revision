# Dictionaries are used to store data values in key:value pairs.

# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

d1 = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(d1)

print(d1["brand"])
print(d1.get("model"))
print(d1.keys())
print(d1.values())

d1.update({"year": 2020})
d1.update({"color": "red"})

print(d1)

d1.pop("color")
d1.popitem()

print(d1)

d2 = d1.copy()
print(d2)