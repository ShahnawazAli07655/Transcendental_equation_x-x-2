import numpy as np
f=lambda x : x*np.log(x)-np.log(2)
f_dash = lambda x : np.log(x)+1
x0=float(input("Guess an approximate solution:"))
n=0
xn=x0-(f(x0)/f_dash(x0))
while abs(xn-x0)>0.00001:
    x0=xn
    xn=x0-(f(x0)/f_dash(x0))
    n=n+1
print("Required value of x is ",xn," after ",n," loops")