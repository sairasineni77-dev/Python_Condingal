num = int(input("Enter a number: "))
odd_under_input = [i for i in range(1, num) if i % 2 != 0]
numbers = [10, 15, 20, 25, 30, 35, 40]
another_odd_list = [i for i in numbers if i % 2 != 0]

print(odd_under_input)
print(another_odd_list)

fruits = ['apple', 'banana', 'cherry', 'mango', 'orange']
updated_fruits = [fruit.capitalize() for fruit in fruits]

print(fruits)
print(updated_fruits)

