def fibonacci(n):
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

def run():
    try:
        num = int(input("enter the position of the Fibonacci number to find: "))
        if num < 0:
            print("please enter a non-negative integer.")
        else:
            print(f"Fibonacci number at position {num} is {fibonacci(num)}")
    except ValueError:
        print("please enter a valid integer.")


if __name__ == "__main__":
    run()
