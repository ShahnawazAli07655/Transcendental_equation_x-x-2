import numpy as np
f = lambda x: x*np.log(x)-np.log(2)
a = float(input("Enter the lower limit: "))
b = float(input("Enter the upper limit: "))
n = 0
while n < 100:
    xn = (a*f(b)-b*f(a))/(f(b)-f(a))
    n = n+1
    if abs(f(xn)) < 0.00001:
        break
    if f(a)*f(xn) < 0:
        b = xn
    else:
        a = xn
print("Required value of x is", xn, "after", n, "loops")