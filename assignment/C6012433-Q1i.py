import os
import sympy as sp
import numpy as np
from numpy import cos
from sympy import *
from sympy.abc import x,y,z
from numpy import e
data = np.genfromtxt("input.csv", delimiter=",")
a1=data[0,0]
a2=data[0,1]
a3=data[0,2]
a4=data[0,3]
a5=data[0,4]

x= float(input("what x value would you like to use"))
v= a1*cos(((a2*x)+a3)+a4*e**(-x*a5))
print(v)
