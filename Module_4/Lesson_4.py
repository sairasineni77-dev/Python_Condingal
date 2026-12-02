class Student:
    _schoolName = 'XYZ School'  # private class attribute

    def __init__(self, name, age):
        self._name=name  # private instance attribute

    def __display(self):  # private method
        print('This is private method.')

std = Student("Bill", 25)
#print(std.__schoolName)

# Creating a Base class
class Base:
    def __init__(self):
        self.a = "GeeksforGeeks"
        self._c = "GeeksforGeeks"

# Creating a derived class
class Derived(Base):
    def __init__(self):

        # Calling constructor of
        # Base class
        Base.__init__(self)
        print("Calling private member of base class: ")
        print(self._c)
# Driver code
obj1 = Derived()
print(obj1.a)
print(obj1._c)

class myClass:
    __privateVar = 27;
    def __privMeth(self):
        print("I'm inside class myClass")

    def hello(self):
        print("Private Variable value: ",myClass.__privateVar)

foo = myClass()
foo.hello()
#print(foo.__privateVar)

class Computer:
    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self.__maxprice))

    def setMaxPrice(self, price):
        self.__maxprice = price

c = Computer()
c.sell()

c.setMaxPrice(1000)
c.sell()

class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "({0}, {1})".format(self.x, self.y)

p1 = Point(2, 3)
print(p1)


