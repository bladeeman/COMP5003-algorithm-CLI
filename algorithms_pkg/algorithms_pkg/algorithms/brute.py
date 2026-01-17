def merge(left, right, ascending=True):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if ascending:
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        else:
            if left[i] >= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr, ascending=True):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid], ascending)
    right = merge_sort(arr[mid:], ascending)

    return merge(left, right, ascending)


def run():
    raw = input("enter numbers separated by spaces: ")
    arr = [float(x) for x in raw.split()]

    order = input("order? (asc/desc): ").strip().lower()
    ascending = (order != "desc")

    sorted_arr = merge_sort(arr, ascending)

    print("Sorted result:", sorted_arr)


if __name__ == "__main__":
    run()
