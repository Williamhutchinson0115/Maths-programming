import sympy as sp
import numpy as np
from sympy.abc import x,y,z

from numpy import cos
from sympy import *
from numpy import e
from numpy import sqrt
from numpy import pi
import random
b=random.randint(1,100)
a=float(input("please choose a number"))

if a==b :
    print ("Wow a guess in 1, are you cheating?")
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
if e>b:
        print("The number you have selected is too large")
else :
    print ("Your number is not large enough guess again")
f=float(input("Take another guess (1 remaining)"))
if f==b :
        print ("Wow a guess in 4,you almost lost.")
else :
    print ("well you suck I guess, thats all folks.")




