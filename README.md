# Transcendental_equation_x^x=2
# Numerical Investigation of the Transcendental Equation \(x^x = 2\)

## Project Overview

This project presents a mathematical and computational investigation of the transcendental equation

\[
x^x = 2
\]

The work explores the properties of the function \(f(x)=x^x\), determines its minimum value, and numerically solves the equation using four different root-finding methods.

Python is used to implement the numerical algorithms, calculate approximate roots, examine convergence behaviour, and compare absolute errors.

## 1. Mathematical Background

Consider the function

\[
f(x)=x^x,\qquad x>0
\]

Taking the natural logarithm,

\[
\ln f(x)=x\ln x
\]

Differentiating with respect to \(x\),

\[
f'(x)=x^x(1+\ln x)
\]

For the stationary point,

\[
1+\ln x=0
\]

which gives

\[
x=\frac{1}{e}
\]

The second derivative is

\[
f''(x)=x^x\left[(1+\ln x)^2+\frac{1}{x}\right]
\]

Since \(f''(x)>0\) for \(x>0\), the stationary point is a minimum.

Therefore, the minimum value is

\[
\boxed{f_{\min}=e^{-1/e}\approx 0.6922006}
\]

This minimum determines the number of positive real solutions of \(x^x=C\):

- If \(C<e^{-1/e}\), there are no positive real solutions.
- If \(C=e^{-1/e}\), there is one positive real solution.
- If \(C>e^{-1/e}\), there are two positive real solutions.

For the present investigation, \(C=2\). Since \(2>e^{-1/e}\), the equation has two positive real solutions. However, this project focuses on the solution with \(x>1\).

## 2. Numerical Formulation

The equation

\[
x^x=2
\]

can be rewritten by taking the natural logarithm:

\[
x\ln x=\ln 2
\]

Defining

\[
f(x)=x\ln x-\ln 2
\]

the problem becomes finding the root of

\[
\boxed{f(x)=0}
\]

The reference value used for calculating absolute errors is

\[
\boxed{x_{\mathrm{exact}}=1.55961046946236934997}
\]

## 3. Numerical Methods

Four numerical root-finding methods are implemented:

1. **Bisection Method:** Repeatedly divides an interval containing a root into two halves.
2. **Newton–Raphson Method:** Uses the function and its derivative to obtain successive approximations.
3. **Secant Method:** Uses two previous approximations to estimate the next root without requiring an explicit derivative.
4. **Regula Falsi Method:** Uses a straight-line interpolation between two points that bracket the root.

The numerical methods are implemented in separate Python scripts.

## 4. Graphical Analysis

The project includes graphical representations of the mathematical function and the numerical results.

### 4.1 Graph of \(y=x^x\)

The graph illustrates the variation of \(x^x\) with \(x\), including its minimum value at \(x=1/e\).

### 4.2 Convergence of Numerical Methods

The convergence graph compares the behaviour of the four numerical methods using the absolute residual:

\[
R_n=|f(x_n)|
\]

A decreasing residual indicates that successive approximations are satisfying the equation more closely.

### 4.3 Absolute Error Comparison

The absolute error is calculated using

\[
E_n=|x_n-x_{\mathrm{exact}}|
\]

This graph compares the accuracy of the four numerical methods with respect to the reference solution.

Both convergence and absolute error are plotted using a logarithmic scale to make the reduction in residual and error easier to examine.

## 5. Numerical Results

The following results were obtained from the original numerical programs:

| Method | Approximate root | Reported loops |
|---|---:|---:|
| Newton–Raphson | 1.55961046946 | 3 |
| Bisection | 1.559610366821289 | 19 |
| Secant | 1.55961046946624 | 6 |
| Regula Falsi | 1.5596085403851447 | 8 |

The absolute error is calculated as

\[
E=|x_{\mathrm{numerical}}-x_{\mathrm{exact}}|
\]

The methods use their respective stopping criteria, so the reported loop counts should not be interpreted as a strictly controlled comparison of computational efficiency.

## 6. Technologies Used

- **Python**
- **NumPy** – Numerical calculations and mathematical operations.
- **Matplotlib** – Graph plotting and visualization.
- **Visual Studio Code** – Code editing and execution.

## 7. Repository Structure

```text
Numerical-Investigation-x-power-x/
│
├── Graph_x_power_x.py
├── Newton_Raphson.py
├── Bisection.py
├── Secant.py
├── Regula_Falsi.py
├── Convergence_of_Methods.py
├── Absolute_Error_Comparison.py
│
├── outputs/
│   ├── Graph_x_power_x.png
│   ├── Convergence_of_Methods.png
│   └── Absolute_Error_Comparison.png
│
└── README.md
```



## 9. Conclusion

This computational investigation demonstrates how different numerical methods can be used to solve a transcendental equation. The mathematical analysis establishes the minimum value of \(x^x\), while the numerical implementation provides approximate solutions using four root-finding techniques.

The convergence and absolute error graphs provide complementary ways to examine the performance and accuracy of the numerical methods.

## Author

**Shah Nawaz Ali**  
Assistant Professor, Department of Physics  
Goalpara College, Assam, India

## License

This project is intended for educational and academic purposes. You may adapt the code with appropriate attribution.
