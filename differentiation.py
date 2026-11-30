import sympy as sp

x = sp.symbols('x')


def differentiate(expression):
    result = sp.diff(expression, x)
    print("Derivative:", result)
