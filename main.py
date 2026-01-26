print("==== SMART CALCULATOR v2 ====")

while True:
    try:
        num1 = float(input("\nEnter first number: "))
        op = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if op == "+":
            print("Result:", num1 + num2)
        elif op == "-":
            print("Result:", num1 - num2)
        elif op == "*":
            print("Result:", num1 * num2)
        elif op == "/":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Error: Division by zero!")
        else:
            print("Invalid operator!")

    except ValueError:
        print("Error: Please enter valid numbers!")

    choice = input("\nDo you want to calculate again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for using Smart Calculator. Bye!")
        break
