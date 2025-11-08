# game.py
# I acknowledge the use of ChatGPT (GPT-5, OpenAI, https://chat.openai.com/)
# to co-create and refine this code.

import random

print("Welcome to the Number Guessing Game!")
number = random.randint(1, 20)

while True:
    guess = int(input("Guess a number between 1 and 20: "))
    if guess == number:
        print("🎉 Correct! You win!")
        break
    elif guess < number:
        print("Too low. Try again!")
    else:
        print("Too high. Try again!")
