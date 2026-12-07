#local variable code 
def student():
    name = "Anjali"
    age = 21
    print(name)
    print(age)

student()

#global variable code 
name = "Anjali"
age = 21

def student():
    print(name)
    print(age)

student()

print(name)
print(age)

#same name different variable 

x = 100  # Global Variable

def my_function():
    x = 50  # Local Variable
    print("Local x =", x)

my_function()

print("Global x =", x)

#using the global keyword
total = 100

def add():
    global total
    total = total + 50
    print(total)

add()

#nested function
def outer(a):
    def inner(b):
        print(a + b)

    inner(20)

outer(10)