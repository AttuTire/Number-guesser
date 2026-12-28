import math
input_ = 0
number = 500
input_ = input("Guess number:  ")
if float(input_) != number:
    while float(input_) != number:
        if float(input_) == number:
            print("Congratulations you got it right")
        elif float(input_) > number:
            input_ = input("Lower!  ")
        elif float(input_) < number:
            input_ = input("Higher!  ")
else:
    print("Congratulations you got it right")