# Simple Calculator

# Convert inputs to numbers
num1 = float(input("Input the first number: ")) 
num2 = float(input("Input the second number: "))

operation = input("""What kind of operation do you want?
 1 for addition
 2 for subtraction
 3 for division
 4 for multiplication
 """)

if operation == "1":
    answer = num1 + num2

elif operation == "2":
    answer = num1 - num2

elif operation == "3":
    if num2 != 0:
        answer = num1 / num2
    else:
        answer = "Error: Cannot divide by zero."

elif operation == "4":
    answer = num1 * num2

else:
    answer = "Invalid operation."

print("Answer:", answer)
