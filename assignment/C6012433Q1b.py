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

M=data
A=M[:,1:6]
print(np.linalg.matrix_power(A,4))
print(np.linalg.det(A))
print(np.linalg.inv(A))
print(np.linalg.eig(A))

