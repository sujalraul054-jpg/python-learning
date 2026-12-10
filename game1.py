import random
number = random.randint(1,10)
attempts = 0
while attempts<5:
    guess = int(input("Enter a Number for a guess between 1 to 10: "))
    attempts += 1
    if guess == number:
        print("Good job, you guessed it correct")
        print("Attempts: ",attempts)
        break
    elif guess>number:
        print("Try a lower number")
    elif guess<number:
        print("Try a larger number")
else:
    print("Game Over")
    print("The number was:", number)