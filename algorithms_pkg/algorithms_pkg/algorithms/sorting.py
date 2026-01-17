# Selection 
def selection_sort(arr, ascending=True):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        idx = i
        for j in range(i + 1, n):
            if ascending and arr[j] < arr[idx]:
                idx = j
            elif not ascending and arr[j] > arr[idx]:
                idx = j
        arr[i], arr[idx] = arr[idx], arr[i]
    return arr

# Bubble
def bubble_sort(arr, ascending=True):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if ascending and arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
            elif not ascending and arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def run():
    raw = input("Enter numbers separated by spaces: ")
    arr = [float(x) for x in raw.split()]

    method = input("Choose sorting method ((s)election/(b)ubble): ").strip().lower()
    if method not in ["s", "b"]:
        print("invalid choice. defaulting to selection sort.")
        method = "selection"

    order = input("order? ((a)sc/(d)esc): ").strip().lower()
    ascending = (order != "desc")

    if method == "selection":
        sorted_arr = selection_sort(arr, ascending)
    else:
        sorted_arr = bubble_sort(arr, ascending)

    print("Sorted result:", sorted_arr)


if __name__ == "__main__":
    run()
