def add(firstNumber, secondNumber):
    result = firstNumber + secondNumber
    print("{0} + {1} ={2}".format(firstNumber, secondNumber, result))


def substruction(firstNumber, secondNumber):
    result = firstNumber - secondNumber
    print("{0} - {1} = {2}".format(firstNumber, secondNumber, result))


def multiplication(firstNumber, secondNumber):
    result = firstNumber * secondNumber
    print("{0} * {1} = {2}".format(firstNumber, secondNumber, result))


def division(firstNumber, secondNumber):
    if secondNumber == 0:
        print("Divison by zero is not allowed")
    else:
        result = firstNumber/secondNumber
        print("{0}/{1} ={2}".format(firstNumber, secondNumber, result))
