num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number"))
try:
    result = num1/num2
except ZeroDivisionError as e:
    print("Cannot divide by zero")
else:
    print("Result:",result)

try:
    num = int(input("Enter a number:"))
except ValueError as e:
    print("Invalid input.Please enter a number")

number =  [1,2,3,4,5]
index = int(input("Enter index:"))
try:
    print("Elements:",number[index])
except IndexError as e:
    print("Index out of range")

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number"))
try:
    result = num1/num2
except ZeroDivisionError as e:
    print("Cannot divide by zero")
else:
    print("Result:",result)

list = [1,2,4,6,5,7]
i = int(input("Enter a index:"))
try:
    a = int(input("Enter a number:"))
    print("Elements:",list[i])
except ValueError as e:
    print("Invalid input")
except IndexError as e:
    print("Index out of range")

class NegativeNumberErrror(Exception):
    pass
num = int(input("Enter a number:"))
if num > 0:
    raise NegativeNumberErrror("Negative numbers are not allowed")