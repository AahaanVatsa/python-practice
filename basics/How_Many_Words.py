while True:
    text = input('Enter a text please.')
    try:
        float(text)
        print('Invalid input.')
    except ValueError:
        words = text.split()
        print('There are ' + str(len(words)) + ' words in this text.')
        break