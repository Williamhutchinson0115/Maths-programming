import os
import sympy as sp
import numpy as np
from sympy.abc import x,y,z

from numpy import cos
from sympy import *
from numpy import e
from numpy import sqrt
from numpy import pi
data = np.genfromtxt("input.csv", delimiter=",")
a1=data[0,0]
a2=data[1,0]
a3=data[2,0]
a4=data[3,0]
a5=data[4,0]

f= a1*cos(((a2*x)+a3)+a4*(e**(-x*a5)))
i = integrate(f,[x,pi,2*sqrt(10)]).evalf()
print(i)
