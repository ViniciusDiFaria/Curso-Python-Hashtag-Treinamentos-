#Basic Calculator

operator = input('Choose one of the operators (+ - * /): ')
num1 = float(input('Enter the first number: '))
num2 = float(input('Enter the second number: '))

if operator == '+':
    print(f'Sum: {num1} + {num2} = {round(num1 + num2)}')
elif operator == '-':
    print(f'Subtraction: {num1} - {num2} = {round(num1 - num2)}')
elif operator == '*':
    print(f'Multiplication: {num1} * {num2} = {round(num1 * num2)}')
elif operator == '/':
    print(f'Division: {num1} / {num2} = {round(num1 / num2)}')
else:
    print('Enter a valid operator!')


