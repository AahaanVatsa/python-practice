words = []
words.clear()
game= "play"
while game == "play":
    new= input("Enter a three letter word:")
    if len(new)!=3 :
        print("That's not a 3-letter word. GAME OVER!")
    else:
        if new in words:
            game = "over"
            print("You already enetered that word. GAME OVER!")
            print("You know" + ' ' + str(len(words)) + ' '+ "3-letter words.")
        else:
                words.append(new)

print(words)