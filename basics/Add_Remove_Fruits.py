def Fruits():
    fruits = ['Apple', 'Banana', 'Cherry']
    choice = input('Do you want to remove a fruit or add a fruit?(1.Remove/2.Add)')
    if choice == '1':
        unwanted_Fruit = input('Which fruit do you want to remove?')
        if unwanted_Fruit.capitalize() in fruits:
            fruits.remove(unwanted_Fruit.capitalize())
            print(fruits)
        else:
            print('This fruit is not in the list.')
    elif choice == '2':
        new_Fruit = input('Which fruit do you want to add?')
        fruits.append(new_Fruit.capitalize())
        print(fruits)
    else:
        print('Invalid Choice.')
        Fruits()
Fruits()