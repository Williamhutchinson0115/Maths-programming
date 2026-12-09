import sympy as sp
import numpy as np
from sympy.abc import x,y,z

import random
b=random.randint(1,100)
while True:
#the while true function makes it so that the except true value can work for each guess.
    try:
        a=int(input("please choose a number between 1 and 100(5 guesses remain)"))
#the int function makes the input an integer for the code to read.
    except ValueError:
            print("Please choose an integer not a letter or decimal")
            continue
    break
if a==b :
    print ("Wow a guess in 1, are you cheating?")
    exit()
if a>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")

while True:
    try:
        c=int(input("please choose a number between 1 and 100(4 guesses remain)"))
    except ValueError:
            print("Please choose an integer not a letter or decimal")
            continue
    break
if c==b :
    print ("Wow a guess in 2, I could do better.")
    exit()
if c>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")

while True:
    try:
        d=int(input("please choose a number between 1 and 100(3 guesses remain)"))
    except ValueError:
            print("Please choose an integer not a letter or decimal")
            continue
    break
if d==b :
    print ("Wow a guess in 3,thats pretty average ")
    exit()
if d>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")
while True:
    try:
        e=int(input("please choose a number between 1 and 100(2 guesses remain)"))
    except ValueError:
            print("Please choose an integer not a letter or decimal")
            continue
    break
if e==b :
    print ("Wow a guess in 4,should I congratulate you?")
    exit()
if e>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")
while True:
    try:
        f=int(input("please choose a number between 1 and 100(Last guess think carefully)"))
    except ValueError:
            print("Please choose an integer not a letter or decimal")
            continue
    break
if f==b :
    print ("Wow a guess in 5, you cut that one close.")
    exit()
else :
    print("You lost, you suck at this, feel free to try again I suppose")

