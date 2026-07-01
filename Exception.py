#Q1
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number"))
try:
    result = num1/num2
except ZeroDivisionError as e:
    print("Cannot divide by zero")
else:
    print("Result:",result)

#Q2
try:
    num = int(input("Enter a number:"))
except ValueError as e:
    print("Invalid input.Please enter a number")

#Q3
number =  [1,2,3,4,5]
index = int(input("Enter index:"))
try:
    print("Elements:",number[index])
except IndexError as e:
    print("Index out of range")

#Q4
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number"))
try:
    result = num1/num2
except ZeroDivisionError as e:
    print("Cannot divide by zero")
else:
    print("Result:",result)

#Q5
try:
    file = open("student.txt","w")
except FileNotFoundError as e:
    print("File does not found")
finally:
    print("File operation completed")

#Q6
list = [1,2,4,6,5,7]
i = int(input("Enter a index:"))
try:
    a = int(input("Enter a number:"))
    print("Elements:",list[i])
except ValueError as e:
    print("Invalid input")
except IndexError as e:
    print("Index out of range")

#Q7
class NegativeNumberError(Exception):
    """Custom exception for negative numbers."""
    pass
try:
    user_input = float(input("Enter a number: "))
    if user_input < 0:
        raise NegativeNumberError("Negative numbers are not allowed.")
    print(f"You entered a valid number: {user_input}")
except NegativeNumberError as e:
    print(e)
except ValueError:
    print("Invalid input. Please enter a valid number.")

