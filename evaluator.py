import math


def evaluate_function(expression, x):
    allowed_functions = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "log": math.log,
        "exp": math.exp,
        "abs": abs,
        "pi": math.pi,
        "e": math.e,
        "x": x
    }

    result = eval(expression, {"__builtins__": {}}, allowed_functions)

    return result
