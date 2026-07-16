from datetime import datetime
current_Time = datetime.now()
while True:
    time_Format = input("Which format do you want the time in 1: 12-hour or 2: 24-hour?")
    if time_Format == '1':
        formatted_Time = current_Time.strftime("%I:%M:%S %p")
        print(formatted_Time)
        break
    elif time_Format == '2':
       formatted_Time = current_Time.strftime("%H:%M:%S")
       print(formatted_Time)
       break 
    else:
        print("Invalid Choice. Try Again.")
        continue