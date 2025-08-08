eo = input("Do you want to know if a number is Even or Odd?   (y/n)")

if eo == "y":
    EO = int(input("What is the number?"))

    if EO % 2 == 0:
        print("Even")
    else:
        print("Odd")

elif eo == "n":
    while True:
    
        operation = input("Enter an operation (add, subtract, multiply, divide, or stop): ")
        input("Do you want to know if the Result is even or odd?   (y/n): ")

        if operation == "stop":
            break

        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))

        if operation == "add":
            result = number1 + number2
        elif operation == "subtract":
            result = number1 - number2
        elif operation == "multiply":
            result = number1 * number2
        elif operation == "divide":
            result = number1 / number2

        if result % 2 == 0:
            print(f"The result of {operation} {number1} and {number2} is {result} and is a Even number.")
        else:
            print(f"The result of {operation} {number1} and {number2} is {result} and is an Odd number.")
