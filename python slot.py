import random
def spin_row():
    symbol = ['🍒','🍉','⭐','🔔','🍋']
    return [random.choice(symbol) for _ in range(3)]
def print_row(row):
    print(' | '.join(row))
def get_payout(row,Bet):
    if row[0]==row[1]==row[2]:
        if row[0]=='🍒':
            return Bet*3
        elif row[0]=='🍉':
            return Bet*4
        elif row[0]=='⭐':
            return Bet*5
        elif row[0]=='🔔':
            return Bet*6
        elif row[0]=='🍋':
            return Bet*7
    else:
            return 0
        
def main():
    Balance = 100
    print('*************************')
    print('Welcome to python slot')
    print('Symbols: 🍒 🍉 ⭐ 🔔 🍋')
    print('*************************')
    while Balance>0:
        print(f'Your Balance is {Balance}$')
        Bet = input('Enter the amount of bet:')
        if not Bet.isdigit():
            print('Please enter correct amount of bet')
            continue
        Bet = int(Bet)
        if Bet>Balance:
            print('Insufficient balance')
            continue
        if Bet<=0:
            print('Bet must be greater then 0')
            continue
        Balance -= Bet
        row = spin_row()
        print('spinning...\n')
        print_row(row)
        payout = get_payout(row,Bet)
        if(payout>0):
            print(f'You won {payout}$')
        else:
            print('sorry you lost!')
        choice = input('You want to play again(y/n):').lower()
        if(choice=='y'):
            continue
        elif(choice=='n'):
            print('Thanks for playing')
            print(f'you won {Balance}$')
            break
        else:
            print('invalid choice')
            continue
        
if __name__ == '__main__':
    main()