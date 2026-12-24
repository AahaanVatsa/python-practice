# Imports time module.
import time

# Assigned start and stop for the range.
start_Value = int(input('From what number do you want to start printing?'))
stop_Value = int(input('Until what number do you want to print?'))


num = start_Value # Counting variable


delay = (stop_Value/2)/100 # Assign delay value

if stop_Value<35:
    delay = 0.5
if stop_Value>65:
    delay = 0.5
    
# Will run the loop the amount of the difference of stop and start values.
for i in range(start_Value, stop_Value):
    num = num+1 # Counting.
    # The check of even or odd.
    num_Type = num/2
    
    # Conditional statements so we can print the numbers.
    if num==0:
        print(num)
    if num_Type==int(num_Type):
        print(num)
        
        # Has a delay of the value of the variable 'delay'.
    time.sleep(delay)
