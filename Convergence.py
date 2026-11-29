import numpy as np
import matplotlib.pyplot as plt

# Defining the function
f = lambda x: x*np.log(x) - np.log(2)

max_iter = 100

# 1. Newton-Raphson Method
def newton_raphson():
    x = 1.0
    history = []
    for i in range(max_iter):
        xn = x - f(x)/(np.log(x)+1)
        history.append(abs(f(xn)))
        if abs(xn-x) < 0.00001:
            break
        x = xn
    return history


# 2. Bisection Method
def bisection():
    a, b = 1.0, 4.0
    history = []
    for i in range(max_iter):
        c = (a+b)/2
        history.append(abs(f(c)))
        if abs(b-a) < 0.00001:
            break
        if f(a)*f(c) < 0:
            b = c
        else:
            a = c
    return history


# 3. Secant Method
def secant():
    x0, x1 = 1.0, 6.0
    history = []
    for i in range(max_iter):
        denominator = f(x1)-f(x0)
        if denominator == 0:
            break
        xn = x1 - f(x1)*(x1-x0)/denominator
        history.append(abs(f(xn)))
        if abs(xn-x1) < 0.00001:
            break
        x0, x1 = x1, xn
    return history


# 4. Regula Falsi Method
def regula_falsi():
    a, b = 1.0, 3.0
    history = []
    for i in range(max_iter):
        xn = (a*f(b)-b*f(a))/(f(b)-f(a))
        history.append(abs(f(xn)))
        if abs(f(xn)) < 0.00001:
            break
        if f(a)*f(xn) < 0:
            b = xn
        else:
            a = xn
    return history


# Calculating my convergence histories
h_newton = newton_raphson()
h_bisection = bisection()
h_secant = secant()
h_regula = regula_falsi()

plt.figure(figsize=(9, 6))

plt.semilogy(range(1, len(h_newton)+1), h_newton,'o-', label='Newton-Raphson')

plt.semilogy(range(1, len(h_bisection)+1), h_bisection,'X-', label='Bisection')

plt.semilogy(range(1, len(h_secant)+1), h_secant, 's-', label='Secant')

plt.semilogy(range(1, len(h_regula)+1), h_regula, 'D-', label='Regula Falsi')

plt.xlabel('Iteration', fontsize=12)
plt.ylabel(r'Absolute Residual $|f(x_n)|$', fontsize=12)
plt.title('Convergence of Numerical Methods for $x^x=2$',fontsize=14)

plt.grid(True, which='both', linestyle='--', alpha=1)
plt.legend()
plt.tight_layout()
plt.show()

