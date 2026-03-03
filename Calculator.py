from Functions import *
while True:
    print("Please enter a number")
    print("1 is addition")
    print("2 is substruction")
    print(" 3 is multiplication")
    print("4 is division")
    print("Enter Q to exit from this program")

    choice = input("Enter your choice :")

    if choice == 'Q' or choice == 'q':
        print("Exiting the program")
        break

    firstNumber = float(input("Enter the first number :"))
    secondNumber = float(input("Please enter secon number as well "))

    if choice == "1":
        add(firstNumber, secondNumber)
    elif choice == "2":
        substruction(firstNumber, secondNumber)
    elif choice == "3":
        multiplication(firstNumber, secondNumber)
    elif choice == "4":
        division(firstNumber, secondNumber)
    else:
        print("Invalid input , please enter a valid input")
