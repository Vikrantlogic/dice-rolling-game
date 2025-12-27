from random import randint  # used to generate random numbers for dice

def roll_one_die():
    # this function rolls one die and returns a number between 1 and 6
    return randint(1, 6)

def roll_dice(dice_count):
    # this function rolls dice based on how many dice the user chooses
    if dice_count == 1:
        die1 = roll_one_die()
        print(f'You rolled: {die1}')
    else:
        die1 = roll_one_die()
        die2 = roll_one_die()
        print(f'You rolled: {die1}, {die2}')


roll_count = 0  # keeps track of how many times the dice were rolled

while True:
    # asking the user if they want to roll the dice
    choice = input("Roll the dice? (y/n): ").lower()

    if choice == "y":
        while True:
            # asking how many dice the user wants to roll
            dice_count = input("How many dice do you want to roll? (1 or 2): ")

            if dice_count == '1':
                roll_dice(1)
                roll_count += 1  # increase roll count after rolling
                break

            elif dice_count == '2':
                roll_dice(2)
                roll_count += 1  # increase roll count after rolling
                break

            else:
                # runs when the user enters something other than 1 or 2
                print("Invalid choice! Please enter 1 or 2.")

    elif choice == 'n':
        # when the user decides to stop the game
        print(f"Thanks for playing! You rolled the dice {roll_count} times.")
        break

    else:
        # runs when the user enters something other than y or n
        print("Invalid choice! Please enter y or n.")
