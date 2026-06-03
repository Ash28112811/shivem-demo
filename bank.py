balance = 0
def show_balance():
    print(f'your balance is {balance}$')
def deposit():
    money = float(input('please enter deposit amount:'))
    if money<=0:
        print('Amount must be greater then 0')
        return 0
    else:
        return money
    
def withraw():
    amount = float(input('Enter the amount you want to withraw:'))
    if(amount<=0):
        print('amount must be greater then 0')
        return 0
    elif(amount>balance):
        print('insuficient amount')
        return 0
    else:
        return amount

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
            balance -= withraw()
        elif choice=='4':
            break
        else:
            print('Please select correct choice')
