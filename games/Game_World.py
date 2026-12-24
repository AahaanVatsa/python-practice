# Imported the the functions from their original modules.
from Number_Guessing import *
from Quiz_Game import *

# Defining the function for further use.
def game_World():
    #Welcoming user and giving them the game options.
    print('Hello. Welcome to Game World!')
    print('Which game would you like to play: ')
    print('1: Quiz Game')
    print('2: Number Guessing')
    choice= input('Enter the number of your choice: ')
    
    # Run quiz_Game
    if choice=='1':
        print('Welcome to the Quiz Game!')
        quiz_Game()
    # Run number_Guessing
    elif choice=='2':
        print('Welcome to the Number Guessing Game!')
        number_Guessing()
    # Invalid Number
    else:
        print('Invalid Number. Please enter 1 or 2.')
        
# Run code
if __name__=="__main__":
    game_World()
