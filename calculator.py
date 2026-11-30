from evaluator import evaluate_function


def generate_value_table(expression):
    start = float(input("Enter starting x value: "))
    end = float(input("Enter ending x value: "))
    step = float(input("Enter interval: "))

    if step <= 0 or start > end:
        print("Invalid range or interval!")
        return

    print("\n-------------------------")
    print(f"{'X':<12} {'Y':<12}")
    print("-------------------------")

    x = start

    while x <= end + 0.000000001:
        try:
            y = evaluate_function(expression, x)
            print(f"{x:<12.2f} {y:<12.4f}")

        except (ValueError, ZeroDivisionError, OverflowError):
            print(f"{x:<12.2f} Undefined")

        x = round(x + step, 10)

    print("-------------------------")
