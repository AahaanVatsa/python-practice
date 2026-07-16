age= int(input("Enter your age please."))
match(age):
    case (0):
        print("Go back to your mom's lap!")
    case (1 | 2 | 3):
        print("You are in preschool.")
    case (4 | 5):
        print("You are in Pre-K! If you're 5, you might be in Kindergarten!")
    case(6 | 7 | 8 | 9 | 10 ):
        print("You are in Elementary School! ")
    case(11):
        ("You are in Elementary or in Middle School!")
    case (12 | 13 | 14 | 15):
        print("You are in Middle School!")
    case( 16 | 17 | 18 | 19):
        print("You are in High School!")
if age>19:
    print("You are in college or have graduated!!")