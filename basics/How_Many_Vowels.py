word = input("Enter a word please.")
length = len(word)
count = 0
for i in range(length):
    if word[i] in 'aeiouAEIOU':
        count = count+1
print("There are/is" + ' ' + str(count) + ' ' +  "vowel(s) in the word you entered.")