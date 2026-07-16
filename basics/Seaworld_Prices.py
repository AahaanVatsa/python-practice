month= input("Which month are you visiting in?")
people= int(input("How many people are coming?"))
kids_Less6= int(input("How many guests do you have less than 6?"))
discount= 0
price_PerPerson= 50
if kids_Less6>0:
    people= people- kids_Less6
if month in 'JulyAugustSeptember':
    discount= 10 
total_Price= people*(price_PerPerson-price_PerPerson*discount/100)
print("Your expense is" + ' ' + '$'  + str(total_Price) + '.')