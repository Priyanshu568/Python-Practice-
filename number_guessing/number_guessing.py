import random

secret_number = random.randint(1, 100)

attempts = 0

while True:
    attempts += 1
    guess = int(input("Guess a number between 1 to 100 : "))

    if guess<secret_number :
        print("Too Low !")
    elif guess>secret_number:
        print( "Too High !")
    else: 
        print(" You Won !")
        break