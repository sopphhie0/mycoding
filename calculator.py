while True:
    try:
        
        num1 = float(input('Enter the first number: '))
        operator = input('Enter the operator (+, -, *, /): ')
        num2 = float(input('Enter the second number: '))

        if operator != ('+', '-', '*', '/'):
            raise ValueError

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
           
            if num2 == 0:
                raise ZeroDivisionError
            result = num1 / num2

    except ValueError as e:
        print('VALUE ERROR: Please enter valid numbers or a correct operator:', e)

    except ZeroDivisionError as e:
        print('DIVISION ERROR: Cannot divide by zero', e)

    except Exception as e:
        print('UKNOWN ERROR', e)

    else:
        print(f'Calculation succesfull! {num1} {operator} {num2} = {result}')

    finally:
        print('Done!!!!')
    
    again = input("Again? (enter to continue, q to quit): ")
    if again == 'q':
        break
