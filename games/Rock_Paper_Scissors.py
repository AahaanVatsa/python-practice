import random
choices = ['Rock', 'Paper', 'Scissors']
while True:
    user_Choice = input("Choose: Rock, Paper, or Scissors(Quit to Stop)").capitalize()
    computer_Choice = random.choice(choices)
    if (user_Choice not in choices and user_Choice != 'Quit'):
        print('Invalid Output. Try Again.')
        continue
    elif user_Choice == 'Quit':
        break
    else:
        print(f"You chose {user_Choice}, Computer chose {computer_Choice}.")
        if user_Choice == computer_Choice:
            print("It's a Tie!!")
        elif(user_Choice == 'Rock' and computer_Choice == 'Scissors')or(user_Choice == 'Paper' and computer_Choice == 'Rock')or(user_Choice == 'Scissors' and computer_Choice == 'Paper'): 
            print("You Win!!")
        else:
            print("You Lose!!")
        replay = input('Do you want to play again?(Yes/No)').capitalize()
        if replay == 'Yes':
            continue
        else:
         break