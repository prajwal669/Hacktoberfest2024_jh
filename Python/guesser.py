import random
target_number= random.randent(1,100)
guess = 0 
while guess!= target_number:
    guess = int(input("guess a number between 1 and 100"))
if guess < target_number:
    print("Too low!")
elif guess > target_number:
    print("too high!")
print("you guessed it !")
