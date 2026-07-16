#Imported the the functions from their original modules.
from NumberGuessing import *
from QuizGame import *
#Defining the function for further use.
def game_World():
    #Welcoming user and giving them the game options.
    print('Hello. Welcome to Game World!')
    print('Which game would you like to play: ')
    print('1: Quiz Game')
    print('2: Number Guessing')
    choice= input('Enter the number of your choice: ')
    #Used this to run quiz_Game since that is the user's choice.
    if choice=='1':
        print('Welcome to the Quiz Game!')
        quiz_Game()
    #Used this to run number_Guessing since that is the user's choice.
    elif choice=='2':
        print('Welcome to the Number Guessing Game!')
        number_Guessing()
    #Used this to tell user that they have entered an invalid number.
    else:
        print('Invalid Number. Please enter 1 or 2.')
#Used this if statement so code does not run without being called after being imported in another file.
if __name__=="__main__":
    game_World()