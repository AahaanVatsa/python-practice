# Define game function
def number_Guessing():
    import random 
    number= random.randint(1,100)
    attempts= 0
    ready= input('Are you ready to play? (Yes or No?)')
    
    if ready.upper()== 'NO':
        print('No problem. See you next time!')
        exit()
    if ready.upper()== 'YES':
        # Infinite loop until correct guess
        while True:
            guess= int(input('Enter your guess please(1-100).')) 
            if guess == number:
                attempts= attempts + 1
                print('Congrats! You guessed correctly!')
                print('It took you' + ' ' + str(attempts) + ' '  + 'attempts.')
                break
            if guess>number:
                print('Too High! Try Again.')
                attempts= attempts + 1
                continue
            if guess< number:
                print('Too Low! Try Again.')
                attempts= attempts + 1
                continue
            
# Allow code to run
if __name__=="__main__":
    number_Guessing()
