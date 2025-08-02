print("Welcome to Your Calculator!")
First_number = int(input("Enter the first number: "))
Second_number = int(input("Enter the second number: "))

print("Choose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

operation = input("Enter the number corresponding to the operation: ")
if operation == "1":
    result = First_number + Second_number
    print(f"{First_number} + {Second_number} = {result}")
elif operation == "2":
    result = First_number - Second_number
    print(f"{First_number} - {Second_number} = {result}")
elif operation == "3":
    result = First_number * Second_number
    print(f"{First_number} * {Second_number} = {result}")
elif operation == "4":
    if Second_number != 0:
        result = First_number / Second_number
        print(f"{First_number} / {Second_number} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation selected.")