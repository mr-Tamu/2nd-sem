try:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    divide= first_number / second_number
    print("your division is=",divide)
except ZeroDivisionError:
    print('cannot divide by zero')