# Objective: Create a command-line calculator supporting basic operations.
def Add(y, z):
    return y + z
def Substraction(y, z):
    return y - z
def Multiply(y, z):
    return y * z
def Divide(y, z):
    if z == 0:
        print("Error")
        return None
    return y / z

while True:
    print("\n Basic Calculator ")
    print("1:- Add ")
    print("2:- Substraction ")
    print("3:- Multiply ")
    print("4:- Divide ")
    print("5:- Exit ")
    choice = input("Choose an Option (1 to 5 ): ")
    if choice == "5":
        print("Extit there is no option ")
        break
    num1 = float(input("Enter first number : "))
    num2 = float(input("Enter second number : "))
    if choice == "1":
        print(f"Result: {num1} + {num2} =", Add(num1, num2))
    elif choice == "2":
        print(f"Result: {num1} - {num2} =", Substraction(num1, num2))
    elif choice == "3":
        print(f"Result: {num1} * {num2} =", Multiply(num1, num2))
    elif choice == "4":
        result = Divide(num1, num2)
        if result is not None:
            print(f"Result: {num1} / {num2} =", result)
    else:
        print("Invalid choice. Choose between 1 To 5.")
