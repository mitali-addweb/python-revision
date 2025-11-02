# class person:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# p1 = person("mitali", 21)

# print(p1.name)
# print(p1.age)




# class Dog:
#     def speak(self):
#         print("bark!!")

# d = Dog()
# d.speak()


# class Laptop:
#     def __init__(self, brand, RAM, price):
#         self.brand = brand
#         self.RAM = RAM
#         self.price = price
    
#     def __str__(self):
#         return f"This is {self.brand} laptop, with {self.RAM} RAM. It costs {self.price} rs."

# l1 = Laptop("HP","16 GB", 54000)
# print(l1)



# Write a class Person and a subclass Employee that adds extra attribute salary.
# class Person:
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address

# class Employee(Person):
#     def __init__(self, name, address, emp_id, designation):
#         super().__init__(name, address)  
#         self.emp_id = emp_id
#         self.designation = designation

#     def detail(self):
#         print('Employee Details:')
#         print('Name:', self.name)
#         print('Address:', self.address)
#         print('Employee ID:', self.emp_id)
#         print('Designation:', self.designation)

# emp = Employee("Mitali", "Ahmedabad", 101, "Software Developer")
# emp.detail()


# polymorphism
class Dog:
    def speak(self):
        print("bark")

class Cat:
    def speak(self):
        print("meow")

d1 = Dog()
d1.speak()
c1 = Cat()
c1.speak()