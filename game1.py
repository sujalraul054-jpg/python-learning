import random
number = random.randint(1,10)

while True:
    guess = int(input("Enter a Number for a guess between 1 to 10: "))

    if guess == number:
        print("Good job, you guessed it correct")
        break
    elif guess>number:
        print("Try a lower number")
    elif guess<number:
        print("Try a larger number")