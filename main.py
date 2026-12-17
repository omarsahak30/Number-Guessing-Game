import random

secret_number = random.randint(1, 50)
max_tries = 5
won = False

while max_tries > 0 and won == False:
    guess = int(input("\nEnter your guess: "))

    if guess == secret_number:
        won = True
        print("Congratulations your guess was correct")

    else:
        max_tries = max_tries - 1
        if guess < secret_number:
            print("Too low")
        else:
            print("Too high")
        
        difference = abs(guess - secret_number)

        if difference <= 3:
            print("🔥 Hot")
        elif difference <= 7:
            print("🌡️ Warm")
        elif difference <= 15:
            print("🥶 Cold")
        else:
            print("🧊 Ice cold")

        for i in range(max_tries):
            print("❤️", end=" ")
        print()

if won == False:
    print("Game over! The secret number was", secret_number)    