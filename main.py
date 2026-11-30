from graph import plot_graph, compare_graphs
from calculator import generate_value_table
from differentiation import differentiate
from integration import integrate


def display_menu():
    print("=" * 30)
    print("          PYGRAPH")
    print("=" * 30)

    options = {
        1: "Plot a function",
        2: "Compare functions",
        3: "Generate value table",
        4: "Differentiation",
        5: "Integration",
        6: "Exit"
    }

    for key, value in options.items():
        print(f"{key}. {value}")


def get_choice():
    while True:
        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "6"]:
            return choice

        print("Enter a valid choice!")


def input_function():
    return input("Enter the function: ")


while True:
    display_menu()
    choice = get_choice()

    if choice == "1":
        expression = input_function()
        plot_graph(expression)

    elif choice == "2":
        expression1 = input("Enter the first function: ")
        expression2 = input("Enter the second function: ")
        compare_graphs(expression1, expression2)

    elif choice == "3":
        expression = input_function()
        generate_value_table(expression)

    elif choice == "4":
        expression = input_function()
        differentiate(expression)

    elif choice == "5":
        expression = input_function()
        integrate(expression)

    elif choice == "6":
        print("Thank you for using PyGraph!")
        break
