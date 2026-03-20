import time

def get_side(side_name):
    while True:
        try:
            value = float(input(f'Enter the length of {side_name}: '))
            if value <= 0:
                raise ValueError('Input MUST be a positive number')
            return value
        except ValueError as e:
            print(f'Invalid input: {e}. Please try again')
        except Exception as e:
            print('Something went wrong..')

def calculate_sum(sides):
    return sum(sides)

def main():
    print('Triangle Checker')
 
    sides = []
    for i in range(1, 4):
        side = get_side(f'side {i}')
        sides.append(side)

    print('Calculating...')
    time.sleep(2)

    sides.sort()

    if sides[0] + sides[1] > sides[2]:
        print(f'The triangle with sides {sides} is REAL.')
    else:
        print(f'The triangle with sides {sides} is NOT REAL.')

if __name__ == '__main__':
    main()