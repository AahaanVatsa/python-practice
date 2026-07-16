vowels = "aeiouAEIOU"
count = 0

with open("URFILEPATH", "r") as file:
    text = file.read()

for letter in text:
    if letter in vowels:
        count += 1

print("Number of vowels:", count)