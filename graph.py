import turtle
from evaluator import evaluate_function


def plot_graph(expression):
    turtle.TurtleScreen._RUNNING = True  
    screen = turtle.Screen()
    screen.title("PyGraph - Function Plotter")
    screen.setup(width=1280, height=720)
    screen.setworldcoordinates(-10, -10, 10, 10)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()

    pen.penup()
    pen.goto(-10, 0)
    pen.pendown()
    pen.goto(10, 0)

    pen.penup()
    pen.goto(0, -10)
    pen.pendown()
    pen.goto(0, 10)

    pen.color("blue")
    pen.pensize(2)

    first_point = True

    for i in range(2001):
        x = -10 + i * 0.01

        try:
            y = evaluate_function(expression, x)

            if -10 <= x <= 10 and -10 <= y <= 10:
                if first_point:
                    pen.penup()
                    pen.goto(x, y)
                    pen.pendown()
                    first_point = False
                else:
                    pen.goto(x, y)
            else:
                first_point = True

        except (ValueError, ZeroDivisionError, OverflowError):
            first_point = True

    screen.mainloop()


def compare_graphs(expression1, expression2):
    turtle.TurtleScreen._RUNNING = True 
    screen = turtle.Screen()
    screen.title("PyGraph - Function Comparison")
    screen.setup(width=1280, height=720)
    screen.setworldcoordinates(-10, -10, 10, 10)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()

    pen.penup()
    pen.goto(-10, 0)
    pen.pendown()
    pen.goto(10, 0)

    pen.penup()
    pen.goto(0, -10)
    pen.pendown()
    pen.goto(0, 10)

    for expression, color in [(expression1, "blue"), (expression2, "red")]:
        pen.color(color)
        pen.pensize(2)
        first_point = True

        for i in range(2001):
            x = -10 + i * 0.01

            try:
                y = evaluate_function(expression, x)

                if -10 <= x <= 10 and -10 <= y <= 10:
                    if first_point:
                        pen.penup()
                        pen.goto(x, y)
                        pen.pendown()
                        first_point = False
                    else:
                        pen.goto(x, y)
                else:
                    first_point = True

            except (ValueError, ZeroDivisionError, OverflowError):
                first_point = True

    screen.mainloop()
