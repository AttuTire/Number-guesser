#Import
import random

#Set variables
MaxNumber = input("Max number:  ")
input_ = 0
number = random.randint(1, int(MaxNumber))
input_ = input("Guess number:  ")
Min_nm = 0
Max_nm = MaxNumber
if float(input_) != int(input_):
    print("No decimals")
    exit()

#Say if you got it right or wrong
if int(input_) != number:
    while int(input_) != number:
        if int(input_) > number:
            print("Lower!")
            if int(Max_nm) >= int(input_):
                Max_nm = int(input_)
            print("number is now between", Min_nm ,"and", Max_nm)
            input_ = input()
            if float(input_) != int(input_):
                print("No decimals")
                exit()
        elif int(input_) < number:
            print("Higher!")
            if int(Min_nm) <= int(input_):
                Min_nm = int(input_)
            print("number is now between", Min_nm ,"and", Max_nm)
            input_ = input()
            if float(input_) != int(input_):
                print("No decimals")
                exit()

print("Congratulations you got it right")