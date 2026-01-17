from collections import Counter


def calculate_statistics(arr):
    n = len(arr)
    if n == 0:
        return None

    sorted_arr = sorted(arr)

    minimum = sorted_arr[0]
    maximum = sorted_arr[-1]

    if n % 2 == 1:
        median = sorted_arr[n // 2]
    else:
        median = (sorted_arr[n // 2 - 1] + sorted_arr[n // 2]) / 2

    freq = Counter(arr)
    max_count = max(freq.values())
    mode = [k for k, v in freq.items() if v == max_count]
    if len(mode) == n:
        mode = None

    mid = n // 2
    if n % 2 == 0:
        lower_half = sorted_arr[:mid]
        upper_half = sorted_arr[mid:]
    else:
        lower_half = sorted_arr[:mid]
        upper_half = sorted_arr[mid+1:]

    l = len(lower_half)
    if l % 2 == 1:
        q1 = lower_half[l // 2]
    else:
        q1 = (lower_half[l // 2 - 1] + lower_half[l // 2]) / 2

    u = len(upper_half)
    if u % 2 == 1:
        q3 = upper_half[u // 2]
    else:
        q3 = (upper_half[u // 2 - 1] + upper_half[u // 2]) / 2

    return minimum, maximum, mode, median, q1, q3


def run():
    raw = input("please enter numbers separated by spaces: ")
    arr = [float(x) for x in raw.split()]

    result = calculate_statistics(arr)
    if result is None:
        print("empty array entered.")
        return

    minimum, maximum, mode, median, q1, q3 = result

    print(f"largest: {maximum}")
    print(f"smallest: {minimum}")
    print(f"mode: {mode}")
    print(f"median: {median}")
    print(f"1st quartile (Q1): {q1}")
    print(f"3rd quartile (Q3): {q3}")


if __name__ == "__main__":
    run()
