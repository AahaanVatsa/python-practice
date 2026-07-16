import random
ready= input("Are you ready to order?(Yes or No)")
if(ready=="Yes"):
    adults= int(input("How many adults do you have(>10)?"))
    youth= int(input("How many kids do you have(4-10)?"))
    youth_Cost= youth*10
    adults_Cost= adults*20
    total_Expense= youth_Cost+adults_Cost
    print("Your total expense is"+ ' ' + '$' + str(total_Expense) + '.')
    table= input("Should I book your table?(Yes or No)")
    if(table=="Yes"):
        print("Your token number is "+ str(round(random.randint(1,200))) + '.')
    else:
        print("No Problem. Thank You!!")
else:
    print("Ok. No Problem.")