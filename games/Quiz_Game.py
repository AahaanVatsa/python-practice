#Defining a function here
def quiz_Game():
    questions = {'What is the capital of France?':'Paris', 'What is 2+2':'4', 'What is the capital of Japan':'Tokyo', 
                 'What is the chemical symbol for water?':'H2O', 
                 'What is the largest planet in our solar system?':'Jupiter'}
    score = 0
    print('Welcome to the Quiz Game!')
    print('Answer the following questions:')
   #Loop to traverse through the dictionary items
    for question, correct_Answer in questions.items():
        answer = input(question + ' ').strip()
        if answer.lower() == correct_Answer.lower():
           score +=1
        else:
            print('Incorrect! The correct answer is'+ ' '+str(correct_Answer)+'.')
    print('Your final score is ' + str(score) + ' out of '+ str(len(questions)))
#Used this if statement so code does not run without being called after being imported in another file.
if __name__=="__main__":
    quiz_Game()