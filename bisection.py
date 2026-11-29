import numpy as np
f = lambda x: x*np.log(x)-np.log(2)
a = float(input("Enter the lower limit: "))
b = float(input("Enter the upper limit: "))
n = 0
while abs(b-a) > 0.00001:
    c = (a+b)/2
    if f(a)*f(c) < 0:
        b = c
    else:
        a = c
    n = n+1
print("Required value of x is", c, "after", n, "loops")
