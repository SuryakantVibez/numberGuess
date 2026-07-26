# Lets try to make number guess as a quick project
import random
difficulty = int(input("Enter difficulty, greater means harder: "))
chances = int(input("Enter the number of chances you want: "))
number = int(random.randint(1, difficulty))
guess = 0; tries = 1
while not (number == guess):
    if tries <= chances:
        guess = int(input("Take a guess: "))
        tries += 1
        if number > guess:
            print("Too small")
        elif number < guess:
            print("Too big")
        elif number == guess:
            print("Yes! The number is", number, ", you took", tries ,"tries")
            break
    else:
        print("You lost... the number was", number)
        break
