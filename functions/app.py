from functions import add, sub, mul, div, data

def calculator():
    while True:
        print('1. Add')
        print('2. Sub')
        print('3. Mul')
        print('4. Div')
        print('5. Exit')
        
        print(data)

        choice = int(input('Enter calculation choice: '))

        if choice in [1, 2, 3, 4]:
            x = int(input('Enter first number: '))
            y = int(input('Enter second number: '))

            if choice == 1:
                add(x, y)
            elif choice == 2:
                sub(x, y)
            elif choice == 3:
                mul(x, y)
            else:
                div(x, y)
                
        elif choice == 5:
            print('Program ended.')
            break
        else:
            print('Invalid value.')