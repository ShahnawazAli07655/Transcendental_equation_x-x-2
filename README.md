# Numerical Investigation of the Transcendental Equation x^x = 2

## Project Overview

This project presents a mathematical and computational investigation of the transcendental equation:


x ^ x = 2


The project explores the mathematical properties of the function f(x)=x ^ x , determines its minimum value, and solves the equation numerically using four different root-finding methods.

Python is used to implement the numerical algorithms, calculate approximate roots, study convergence behaviour, and compare absolute errors.

## 1. Mathematical Analysis

Consider the function:


f(x)=x ^ x,for x>0


Taking the natural logarithm:

$$
\ln (f(x))=x\ln x
$$

Differentiating with respect to $x$:

$$
f'(x)=x to the power( x (1+\ln x) )
$$

For the stationary point:

$$
1+\ln x=0
$$

Therefore,

$$
x= 1/e
$$

The second derivative is:

$$
f''(x)= x to_'the__power x )\left[(1+\ln x)to__the__power(2)+\frac{1}{x}\right]
$$

Since $f''(x)>0$ for $x>0$, the stationary point is a minimum.

The minimum value is:

$$
\boxed{f_{\min}=\exp((-1/e))\approx 0.6922006}
$$

This minimum determines the number of positive real solutions of $x^x=C$:

- If $C<\exp((-1/e))$, there are no positive real solutions.
- If $C=\exp((-1/e))$, there is one positive real solution.
- If $C>\exp((-1/e))$, there are two positive real solutions.

For this project, $C=2$. Therefore, two positive real solutions exist. The numerical comparison focuses on the solution greater than 1.

## 2. Numerical Formulation

The equation:


x ^ x=2


Taking the natural logarithm:

$$
x\ln x=\ln 2
$$

We define:

$$
f(x)=x\ln x-\ln 2
$$

The problem is reduced to finding the root of:

$$
\boxed{x\ln x-\ln 2=0}
$$

The reference value used for absolute error calculations is:

$$
x_{\mathrm{exact}}=1.55961046946236934997
$$

It is taken from [Wolfram Alpha](Wolfram.png)
## 3. Numerical Methods

The equation is solved using four numerical root-finding methods:

1. **[Bisection Method](bisection.py):** Repeatedly divides an interval containing a root into two halves.
2. **[Newton-Raphson Method](NR.py):** Uses the function and its derivative to obtain successive approximations.
3. **[Secant Method](secant.py):** Uses two previous approximations to estimate the next root without explicitly calculating the derivative.
4. **[Regula Falsi Method](Regula_Falsi.py):** Uses linear interpolation between two points that bracket the root.



Each method is implemented in a separate Python script.

## 4. Graphical Analysis

### 4.1 Graph of y = x ^ x

[View Python Code](conference_minimum_value.py)

![Graph of x^x](minoutput.png)

The graph illustrates the variation of x^x with $x$ and identifies its minimum value at $x=1/e$.

### 4.2 Convergence of Numerical Methods

[View Python Code](Convergence.py)

![Convergence Graph](convergenceoutput.png)

The convergence behaviour is examined using the absolute residual:

$$
R_n=|f(x_n)|
$$

where $x_n$ is the approximate root at the $n$-th iteration.

The graph compares how rapidly the residual decreases for the four numerical methods.

### 4.3 Absolute Error Comparison

[View Python Code](absolute_error_graph.py)

![Absolute Error Graph](erroroutput.png)

The absolute error is calculated using:

$$
E_n=|x_n-x_{\mathrm{exact}}|
$$

This graph compares the accuracy of the numerical approximations with respect to the reference solution.

Both graphs use a logarithmic scale on the vertical axis.



## 5. Numerical Results

The following results were obtained from the numerical programs:

| Numerical Method | Approximate Root | Reported Loops | Console output |
|---|---:|---:|---:|
| Newton-Raphson | 1.55961046946 | 3 |  [View](NRoutput.png)
| Bisection | 1.559610366821289 | 19 | [View](Bisectionoutput.png)
| Secant | 1.55961046946624 | 6 | [View](secantoutput.png)
| Regula Falsi | 1.5596085403851447 | 8 | [View](regulaoutput.png)

The absolute error is calculated as:

$$
E=|x_{\mathrm{numerical}}-x_{\mathrm{exact}}|
$$

**Note:** The methods use different stopping criteria. Therefore, their reported loop counts should not be interpreted as a strictly controlled comparison of computational efficiency.

## 6. Technologies Used

- Python 3
- NumPy
- Matplotlib
- Visual Studio Code

## 7. Repository Structure

```text

│
├── conference_minimum_value.py
├── NR.py
├── bisection.py
├── secant.py
├── Regula_Falsi.py
├── convergence.py
├── absolute_error_graph.py
│
│   ├── NRoutput.png
│   ├── Bisectionoutput.png
│   ├── secantoutput.png
│   ├── regulaoutput.png
│   ├── minoutput.png
│   ├── convergenceoutput.png
│   ├── erroroutput.png
│   └── Wolfram.png
│
└── README.md
```



## 8. Conclusion

This project demonstrates the application of numerical methods to solve a transcendental equation. The mathematical analysis establishes the minimum value of $x^x$, while the numerical implementation provides approximate solutions using four different root-finding techniques.

The convergence and absolute error graphs provide complementary ways to examine the behaviour and accuracy of these numerical methods.

## Author

**Shah Nawaz Ali**  
Assistant Professor, Department of Physics  
Goalpara College, Assam, India

## License

This project is intended for educational and academic purposes. Appropriate attribution is requested when reusing or adapting the work.
