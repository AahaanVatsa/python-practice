square_Feet = int(input("How much square footage do you want for your house?"))
match square_Feet:
    case size if square_Feet >=1500 and square_Feet <=2999:
        price = str(square_Feet * 175)
        print('Economy House: $' + price)
    case size if square_Feet >=3000 and square_Feet <=3999:
        price = str(square_Feet * 175)
        print('Satndard Property: $' + price)
    case size if square_Feet >=4000 and square_Feet <=4999:
        price = str(square_Feet * 175)
        print('Business Estate: $' + price)
    case size if square_Feet >=5000 and square_Feet <=5999:
        price = str(square_Feet * 175)
        print('Luxury Manor: $' + price)
    case size if square_Feet >=6000 and square_Feet <=6999:
        price = str(square_Feet * 175)
        print('Presigious Homestead: $' + price)
    case size if square_Feet >=7000:
        price = str(square_Feet * 175)
        print('Elite Mansion: $' + price)
    case size if square_Feet <1500:
        print('Sorry, Not Available!')