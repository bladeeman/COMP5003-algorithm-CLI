def is_palindrome(s, i, j, memo):
    if (i, j) in memo:
        return memo[(i, j)]

    if i == j:
        memo[(i, j)] = True
        return True
    if i > j:
        memo[(i, j)] = True
        return True

    if s[i] == s[j]:
        memo[(i, j)] = is_palindrome(s, i + 1, j - 1, memo)
        return memo[(i, j)]
    else:
        memo[(i, j)] = False
        return False


def count_palindromic_substrings(s):
    memo = {}
    count = 0

    for i in range(len(s)):
        for j in range(i, len(s)):
            if is_palindrome(s, i, j, memo):
                count += 1
    return count


def run():
    user_input = input("enter a string: ")
    total = count_palindromic_substrings(user_input)
    print(f"total palindromic substrings: {total}")


if __name__ == "__main__":
    run()
