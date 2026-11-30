import sympy as sp

x = sp.symbols('x')


def integrate(expression):
    result = sp.integrate(expression, x)
    print("Integral:", result, "+ C")
