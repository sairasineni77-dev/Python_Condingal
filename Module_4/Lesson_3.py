# Parent class
class dad:

    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive

    def display(self):
        print("Your eye color is", self.eyes)
        print("You are aggressive", self.aggressive)

# Child class
class son(dad):

    def __init__(self, name, age, eyes, aggressive):
        self.name = name
        self.age = age

        # invoking the __init__ of parent class
        # to access its attributes
        dad.__init__(self, eyes, aggressive)

# Object Creation
obj = son("Penguin", 8, "blue", True)

# Calling method display
obj.display()

class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

school_bus = Bus("School Volvo", 180, 12)
print("Vehicle Name:", school_bus.name, "Speed:", school_bus.max_speed, "Mileage:", school_bus.mileage)

class Person( object ):
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)

class Employee( Person ):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post

        Person.__init__(self, name, idnumber)
a = Employee("Rahul", 886012, 200000, "Intern")
a.display()
