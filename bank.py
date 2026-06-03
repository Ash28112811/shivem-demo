balance = 0
def show_balance():
    print(f'your balance is {balance}$')
def deposit():
    d = float(input('please enter deposit amount:'))
    if d<0:
        print('Amount must be greater then 0')
        return 0
    else:
        return d
    
def withraw():
    pass

while True:
        print('Welcome to python bank')
        print('1.show balance')
        print('2. deposit balance ')
        print('3. withraw')
        print('4.exist')
        choice = input('Enter your choice (1 to 4):')
        if choice=='1':
            show_balance()
        elif choice=='2':
            balance+= deposit()
        elif choice=='3':
            withraw()
        elif choice=='4':
            break
        else:
            print('Please select correct choice')
