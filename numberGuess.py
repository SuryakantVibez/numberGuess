# Lets try to make number guess as a quick project

import random
difficulty = int(input("Enter difficulty, greater means harder: "))
number = int(random.randint(1, difficulty))
guess = 0; tries = 0
while not (number == guess):
    guess = int(input("Take a guess: "))
    tries += 1
    if number > guess:
        print("Too small")
    elif number < guess:
        print("Too big")
print("Yes! The number is", number, ", you took", tries ,"tries")
