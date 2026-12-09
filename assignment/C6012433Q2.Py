import sympy as sp
from sympy import sin
from sympy.abc import x
f=sin((x**2)+3)-sp.exp(x)+5*x**3+6*x**2-4
dy=sp.diff(f,x)
tol = 1e-10
max_iter = 100
roots=[]
for x0 in [i*0.5 for i in range (-20,21)]:
    xn=x0
    for _ in range(max_iter):
        d=float(dy.subs(x,xn))
        
        if abs(d)<1e-12:
            break

        x_next = xn - float(f.subs(x,xn))/d
        
        if abs(x_next-xn) < tol:
            xn = x_next
            
            if abs(float(f.subs(x,xn))) < 1e-8:
                
                if not any(abs(xn-r)<1e-8 for r in roots):
                    
                    roots.append(xn)

            break
            
        xn=x_next
            
print("Solutions found")
for r in sorted(roots):
    print(f"x = {r:.8f}")
