def factorial():
    original_Num = int(input("Which number's factorial do you want to find?"))
    for i in range(original_Num):
        num = original_Num
        num = num-1
        factorial = original_Num*num
    print(factorial)
factorial()