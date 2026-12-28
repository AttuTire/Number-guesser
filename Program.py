#Import
import random

#Set variables
MaxNumber = input("Max number:  ")
input_ = 0
number = random.randint(1, int(MaxNumber))
input_ = input("Guess number:  ")

#Say if you got it right or wrong
if int(input_) != number:
    while int(input_) != number:
        if int(input_) > number:
            input_ = input("Lower!  ")
        elif int(input_) < number:
            input_ = input("Higher!  ")

print("Congratulations you got it right")