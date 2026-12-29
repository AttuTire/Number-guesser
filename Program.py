#Import
import random
import time

#Set variables
MaxNumber = input("Max number:  ")
input_ = 0
number = random.randint(1, int(MaxNumber))
input_ = input("Guess number:  ")
Min_nm = 0
Max_nm = MaxNumber
points = 1
global output_ = ""

#Say if you got it right or wrong
if int(input_) != number:
    while int(input_) != number:
        if int(input_) > number:
            print("Lower!")
            time.sleep(0.4)
            if int(Max_nm) >= int(input_):
                Max_nm = int(input_)
            print("number is now between", Min_nm ,"and", Max_nm)
            input_ = input()
        elif int(input_) < number:
            print("Higher!")
            time.sleep(0.4)
            if int(Min_nm) <= int(input_):
                Min_nm = int(input_)
            print("number is now between", Min_nm ,"and", Max_nm)
            input_ = input()
        points += 1

time.sleep(0.4)
print("Congratulations you got it right")
if points == 1:
    print("You got",points, "point!")
else:
    print("You got",points, "points!")

