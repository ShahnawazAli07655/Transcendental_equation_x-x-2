import numpy as np
f = lambda x: x*np.log(x)-np.log(2)
x0 = float(input("Enter the first initial guess: "))
x1 = float(input("Enter the second initial guess: "))
n = 0
while n < 100:
    xn = x1 - (f(x1)*(x1-x0))/(f(x1)-f(x0))
    n = n+1
    if abs(xn-x1) < 0.00001:
        break
    x0 = x1
    x1 = xn
print("Required value of x is", xn, "after", n, "loops")
