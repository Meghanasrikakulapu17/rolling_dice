import random

def roll_dice():
    return random.randint(1, 6)  # Random number between 1 and 6

def main():
    print(" Welcome to Dice Rolling Simulator ")
    while True:
        input("Press Enter to roll the dice...")
        result = roll_dice()
        print(f"You rolled a {result}!\n")
        
        choice = input("Do you want to roll again? (y/n): ").strip().lower()
        if choice != 'y':
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
