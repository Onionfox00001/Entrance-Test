def string_length_frequently(arr):
    if not arr:
        return []

    length_count = {}
    for s in arr:
        length = len(s)
        if length in length_count:
            length_count[length] += 1
        else:
            length_count[length] = 1

    max_count = max(length_count.values())

    result = []
    for s in arr:
        if length_count[len(s)] == max_count:
            result.append(s)

    return result


if __name__ == "__main__":
    user_input = input("Enter words: ")
    arr = user_input.split()

    if len(arr) == 0:
        print("Error: Please enter at least one word.")
    else:
        print(f"Output: {string_length_frequently(arr)}")
