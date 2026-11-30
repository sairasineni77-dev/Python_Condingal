class IOString():

    def __init__(self):
        self.str1 = ""

    def get_String(self):
        self.str1 = input("Enter String : ")

    def print_Strin(self):
        print("Result is :", self.str1.upper())

str1 = IOString()

str1.get_String()
str1.print_Strin()

class Employee:
    def __init__(self):
        print("Employee created")

    def __del__(self):
        print("Destructor called")

def Create_obj():
    print("Making Object...")
    obj = Employee()
    print("function end...")
    return obj

print("Calling Create_obj() function...")
obj = Create_obj()
print("Program End...")

class pair_elements:

    def twoSum(self, nums, target):
        lookup = {}

        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = -i

value = int(input("Enter sum for which you want to make this search : "))
create_dict_1 = (10,20,30,40,50,60,70,80)
obj_1 = pair_elements()
print(obj_1.twoSum(create_dict_1, value))
#print("index1=%d, index2=%d" %pair_elements().twoSum((10,20,30,40,50,60,70), value))