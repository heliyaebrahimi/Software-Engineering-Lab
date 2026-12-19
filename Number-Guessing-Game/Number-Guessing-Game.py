import random

play_again = "yes"

while play_again == "yes":
    print("\n===== Number Guessing Game =====")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    level = input("Choose difficulty (1/2/3): ")

    if level == "1":
        max_number = 20
        attempts = 7
        print("Easy mode selected.")

    elif level == "2":
        max_number = 50
        attempts = 6
        print("Medium mode selected.")

    elif level == "3":
        max_number = 100
        attempts = 5
        print("Hard mode selected.")

    else:
        print("Invalid choice. Please try again.")
        continue

    secret_number = random.randint(1, max_number)
    won = False

    print(f"\nGuess a number between 1 and {max_number}.")

    while attempts > 0:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < 1 or guess > max_number:
            print(f"Enter a number between 1 and {max_number}.")
            continue

        if guess == secret_number:
            print("Correct! You won!")
            won = True
            break

        elif guess < secret_number:
            print("Your guess is too small.")

        else:
            print("Your guess is too big.")

        attempts -= 1
        print("Remaining attempts:", attempts)

    if not won:
        print("\nGame over!")
        print("The correct number was:", secret_number)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

print("\nThanks for playing!")
