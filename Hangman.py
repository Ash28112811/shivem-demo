import random
words = ['apple','car','train','banana','bike','orange','coconut','mango','potato','box','airplane','city','pizza','onion','computer','mobile','mouse','shark','elephant']
hangman = {0:('  ',
              '  ',
              '  '),
           1:(' o ',
              '  ',
              '  '),
           2:(' o ',
              ' | ',
              '  '),
           3:(' o ',
              '/| ',
              '  '),
           4:(' o ',
              '/|\\',
              '  '),
           5:(' o ',
              '/|\\',
              '/ '),
           6:(' o ',
              '/|\\',
              '/ \\'),}
def display_man(wrong_guesses):
    for line in hangman[wrong_guesses]:
      #   print('**********')
        print(line)
      #   print('**********')
def display_hint(hint):
    print(' '.join(hint))
def display_answer(answer):
    print(' '.join(answer))

answer = random.choice(words)
hint = ['_'] *len(answer)
wrong_guesses = 0
guessed_letter = set()
Running = True
while Running:
    display_man(wrong_guesses)
    display_hint(hint)
    guess = input('Enter your letter:')
    if guess.isdigit():
        print('invalid input')
        continue
    if len(guess)!= 1:
        print('invalid input')
        continue
    if guess in guessed_letter:
        print('{guess} is already guessed')
        guessed_letter.add(guess)
        continue 
    if guess in answer:
        for i in range(len(answer)):
            if answer[i] == guess:
                hint[i] = guess
    else:
         wrong_guesses +=1
    if '_' not in hint:
        display_man(wrong_guesses)
        display_answer(answer)
        print('you win!')
        Running = False
    elif wrong_guesses>=6:
            display_man(wrong_guesses)
            display_answer(answer)
            print('you lost')
            Running = False 