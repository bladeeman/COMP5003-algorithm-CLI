def factorial(n):
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def run():
    try:
        num = int(input("please enter a non-negative integer: "))
        result = factorial(num)
        print(f"the factorial of {num} is {result}.")
    except ValueError as e:
        print("invalid input:", e)


if __name__ == "__main__":
    run()
