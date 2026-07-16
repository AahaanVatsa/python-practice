def S_List():
    shopping = ['Apple','Banana','Cherry']
    choice = input('What do you want to do?(1.Add Items/2.Remove Items/3.View Items)')
    if choice == '1':
        amount = int(input('How many items do you want to add?'))
        for i in range(amount):
            item = input('What item do you want to add?')
            shopping.append(item.capitalize())
        remove = input('Do you want to remove items?(Yes/No)')
        if remove.capitalize() == 'Yes':
            amount = int(input('How many items do you want to remove?'))
            for i in range(amount):
                item = input('What item do you want to remove?')
                if item.capitalize() in shopping:
                    shopping.remove(item.capitalize())
                else:
                    print('This item is not in your list.')
                    continue
            print(shopping)
        else:
            print('Ok')
            print(shopping)
    elif choice == '2':
        amount = int(input('How many items do you want to remove?'))
        for i in range(amount):
            item = input('What item do you want to remove?')
            if item.capitalize() in shopping:
                shopping.remove(item.capitalize())
            else:
                print('This item is not in your list.')
                continue
        print(shopping)
    elif choice == '3':
        print(shopping)
    else:
        print('Invalid Choice.')
        S_List()
S_List()