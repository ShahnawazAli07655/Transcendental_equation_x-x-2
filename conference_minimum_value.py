
import numpy as np
import matplotlib.pyplot as plt

# Defining the function
f = lambda x: x**x

# First derivative
df = lambda x: x**x * (1 + np.log(x))

# Second derivative
d2f = lambda x: x**x * ((1 + np.log(x))**2 + 1/x)

# Finding the stationary point
# df(x) = 0 ==> 1 + ln(x) = 0
xmin = np.exp(-1)

if d2f(xmin) > 0:
    print("Stationary point is a minimum")

ymin = f(xmin)

print("Minimum point =", xmin)
print("Minimum value of f(x) =", ymin)

x = []
y = []

a = 0.01

while a <= 3:
    x.append(a)
    y.append(f(a))
    a = a + 0.01

plt.plot(x, y, '-', color='green',markersize=2, linewidth=1)

plt.scatter(xmin, ymin, color='red',s=45, zorder=5,label='Minimum point')

plt.annotate('Minimum',(xmin, ymin),xytext=(0.48, 0.73))

# Setting my axis limits
plt.xlim(0, 1)
plt.ylim(0.68, 1.01)

plt.xlabel('x')
plt.ylabel(r'$x^x$')
plt.title(r'Graph of $f(x)=x^x$')
plt.grid()
plt.legend()
plt.show()
