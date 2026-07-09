import random
print("Welcome to Number Guessing Game")
num=random.randint(1,100)
print("A number is picked , it's your time to guess the number")
while True:
    guess=int(input("Start guesing the number:"))
    if guess<num:
        print("too small")
    elif guess>num:
        print("too high")
    else:
        print("Hurry ! you guessed it right")
        print(num)
        break
