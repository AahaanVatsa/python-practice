# Imported time module for delay.
import time

# Assigned variables for the number being multiplied and the multiplier.
num = int(input('Enter a number please.'))
multiplier = int(input('Till what do you want to multiply?')) + 1

# For loop will run as many times as the variable multiplier.
for i in range(1,multiplier):
    table = num*i
    print(str(num) + ' ' + '*' + ' ' + str(i) + '=' + ' ' + str(table) )
    
    # Will give delay of one second.
    time.sleep(1)
