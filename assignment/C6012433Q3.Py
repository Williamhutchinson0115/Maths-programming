import sympy as sp
import numpy as np
from sympy.abc import x,y,z
import random
b=random.randint(1,100)
#random integer is selected from the random package and will make the code select a random number from 1-100, setting this as a variable makes it easier to refer to later on.
a=float(input("please choose a number"))

if a==b :
    print ("Wow a guess in 1, are you cheating?")
#These sarcastic comments help to make the game feel less repetative to the player.
    exit()
if a>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")

c=float(input("Take another guess (4 remaining)"))

if c==b :
    print ("Wow a guess in 2, I could do better")
    exit()
if c>b:
        print("The number you have selected is too large")
else:
    print ("Your number is not large enough guess again")
d=float(input("Take another guess (3 remaining)"))
if d==b :
        print ("Wow a guess in 3,thats pretty average.")
        exit()
if d>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")
e=float(input("Take another guess (2 remaining)"))
if e==b :
        print ("Wow a guess in 4,you almost lost.")
        exit()
#simple inequalities help to keep the code clean and easy to understand rather than using complex functions to keep the code smaller. 
if e>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")
f=float(input("Take another guess (1 remaining)"))
if f==b :
        print ("Wow a guess in 4,you almost lost.")
else :
    print ("well you suck I guess, thats all folks.")




