import random
import json

white_numbers = list(range(1, 70))
red_numbers = list(range(1, 27))

def calc_amt(my_numbers, winning_numbers):
    white_matches = len(my_numbers["whites"].intersection(winning_numbers["whites"]))
    red_match = my_numbers["red"] == winning_numbers["red"]

    if white_matches == 5:
        if red_match:
            times_won["5+P"] += 1
            return 500_000_000
        else:
            times_won["5"] += 1
            return 2_000_000
    elif white_matches == 4:
        if red_match:
            times_won["4+P"] += 1
            return 50_000
        else:
            times_won["4"] += 1
            return 100
    elif white_matches == 3:
        if red_match:
            times_won["3+P"] += 1
            return 100
        else:
            times_won["3"] += 1
            return 7
    elif white_matches == 2 and red_match:
        times_won["2+P"] += 1
        return 7
    elif white_matches == 1 and red_match:
        times_won["1+P"] += 1
        return 4
    elif red_match:
        times_won["P"] += 1
        return 4
    else:
        times_won["0"] += 1
        return 0

while True:
    
    while True:
        try:
            tickets_per_drawing = int(input("How many tickets do you want(per drawing)? "))
            if tickets_per_drawing > 0:
                break
            else:
                print("Invalid Input!")
        except ValueError:
            print("Invalid Input!")
    while True:        
        try:
            num_of_drawings = int(input("How many drawings do you want to enter? "))
            if num_of_drawings > 0:
                break
            else:
                print("Invalid Input!")
        except ValueError:
            print("Invalid Input!")
            
    total_spent = 0
    earnings = 0

    times_won = {
        "5+P": 0,
        "5": 0,
        "4+P": 0,
        "4": 0,
        "3+P": 0,
        "3": 0,
        "2+P": 0,
        "1+P": 0,
        "P": 0,
        "0": 0
    }

    for drawing in range(num_of_drawings):
        winning_numbers = {
            "whites": set(random.sample(white_numbers, 5)),
            "red": random.choice(red_numbers)
        }

        for ticket in range(tickets_per_drawing):
            total_spent += 2

            my_numbers = {
                "whites": set(random.sample(white_numbers, 5)),
                "red": random.choice(red_numbers)
            }

            earnings += calc_amt(my_numbers, winning_numbers)

    total_pl = earnings - total_spent

    print(f"\nSpent: ${total_spent:,}")
    print(f"Earnings: ${earnings:,}")
    print(f"Total P/L: ${total_pl:,}\n")

    print(json.dumps(times_won, indent=2))

    while True:
        play_again = input("\nPlay Again? (Y/N): ").strip().lower()

        if play_again == "y":
            break
        elif play_again == "n":
            print("Bye!")
            exit()
        else:
            print("Invalid Input!")