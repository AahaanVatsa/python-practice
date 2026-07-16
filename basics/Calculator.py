operation=input("What operation do you want to do?")
match(operation):
    case "add":
        totalvariables=int(input("How many numbers do you want?"))
        sum= 0
        for i in range(totalvariables):
            num=int(input("Number please."))
            sum= sum+num
        print(sum)
    case "multiply":
        totalvariables=int(input("How many numbers do you want?"))
        product=1
        for i in range(totalvariables):
            num=int(input("Number please."))
            product=num*product
        print(product)
    
        