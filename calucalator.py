# Task to prepare simple calculator as taking inputs from user and doing mathematical operations on it

# Taking  input from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("enter your choice: ")

# Performing calculation based on user choice
if choice == '1':
    result = num1 + num2
    print("you have choosed addition as an choice")
    print("Result:", result)

elif choice == '2':
    result = num1 - num2
    print("you have choosed substraction as an choice")
    print("Result:", result)

elif choice == '3':
    result = num1 * num2
    print("you have choosed multiplication  as your choice ")
    print("Result:", result)

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("you have choosed division as your choice")
        print("Result:", result)
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid choice. Please select a valid operation.")