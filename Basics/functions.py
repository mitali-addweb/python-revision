def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")


# map
# map(function, iterable)

def multiplication(x):
    return x*2

numbers = [2,3,4,5]
result = map(multiplication, numbers)
print(list(result))


# filter
# filter(function, iterable)

def is_positive(num):
    return num > 0

num = [-1,-4,-8,5,7]
result = filter(is_positive, num)
print(list(result))