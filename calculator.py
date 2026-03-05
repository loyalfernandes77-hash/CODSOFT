num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Choose operation: +  -  *  /")
operation = input("Enter operation: ")
match operation:
    case "+":
        result = num1 + num2
    case "-":
        result = num1 - num2
    case "*":
        result = num1 * num2
    case "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    case _:
        result = "Invalid operation"
print("Result:", result)