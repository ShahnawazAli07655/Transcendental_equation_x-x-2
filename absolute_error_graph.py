import numpy as np
import matplotlib.pyplot as plt

# Defining the function
f = lambda x: x*np.log(x) - np.log(2)

# Exact solution from Wolfram Alpha
exact = 1.55961046946236934997

max_iter = 100

# 1. Newton-Raphson Method
def newton_raphson():
    x0 = 1.0
    errors = []
    for i in range(max_iter):
        xn = x0 - f(x0)/(np.log(x0) + 1)
        errors.append(abs(xn - exact))
        if abs(xn - x0) < 0.00001:
            break
        x0 = xn
    return errors


# 2. Bisection Method
def bisection():
    a, b = 1.0, 4.0
    errors = []
    while abs(b-a) > 0.00001 and len(errors) < max_iter:
        c = (a+b)/2
        errors.append(abs(c - exact))
        if f(a)*f(c) < 0:
            b = c
        else:
            a = c
    return errors


# 3. Secant Method
def secant():
    x0, x1 = 1.0, 6.0
    errors = []
    for i in range(max_iter):
        denominator = f(x1) - f(x0)
        if denominator == 0:
            break
        xn = x1 - f(x1)*(x1-x0)/denominator
        errors.append(abs(xn - exact))
        if abs(xn-x1) < 0.00001:
            break
        x0, x1 = x1, xn
    return errors


# 4. Regula Falsi Method
def regula_falsi():
    a, b = 1.0, 3.0
    errors = []
    for i in range(max_iter):
        xn = (a*f(b)-b*f(a))/(f(b)-f(a))
        errors.append(abs(xn - exact))
        if abs(f(xn)) < 0.00001:
            break
        if f(a)*f(xn) < 0:
            b = xn
        else:
            a = xn
    return errors


# Calculating errors
e_newton = newton_raphson()
e_bisection = bisection()
e_secant = secant()
e_regula = regula_falsi()


# Plotting my absolute error comparison graph
plt.figure(figsize=(9,6))

plt.semilogy(e_newton, 'o-', label='Newton-Raphson')
plt.semilogy(e_bisection, 's-', label='Bisection')
plt.semilogy(e_secant, 'X-', label='Secant')
plt.semilogy(e_regula, 'd-', label='Regula Falsi')

plt.xlabel('Iteration Number')
plt.ylabel('Absolute Error')
plt.title('Absolute Error Comparison of Numerical Methods')

plt.legend()
plt.grid(True, which='both', linestyle='--', alpha=1)
plt.tight_layout()
plt.show()
