
x=3

def sum(a,b):
    return a+b

print(x)

print(sum(2,3))

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age 
    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
     
     

print(Person)

print(Person.greet)
        
print(person1=Person("Alice",30))

print(person1.greet())
