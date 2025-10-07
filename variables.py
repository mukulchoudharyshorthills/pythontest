x=str(3)
y=int(3)
z=float(3)
print(x)
print(y)
print(z)
#types of variables
print(type(x))
print(type(y))
print(type(z))

my_name = "Mukul"
print("Hello, " + my_name)
#casting
age = 20
txt = "My name is Mukul, and I am {}"
print(txt.format(age))
#multiple variables
name, age, country = "Mukul", 20, "India"
print(name, age, country)
#unpack collection
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x, y, z)