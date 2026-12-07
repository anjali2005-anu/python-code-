#class classname:
    #statement

class Student:
    name = "Anjali"
    age = 21
    college_name = "Arya College"
# Creating Object
s1 = Student()

# Accessing variables
print(s1.name)
print(s1.age)
print(s1.college_name)


#defining init problem and self problem
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Object creation
s1 = Student("Anjali", 21)

s1.display()
    