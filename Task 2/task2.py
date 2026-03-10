def sum_of_two_integers(arr):
    if len(arr) < 2:
        raise ValueError("Array must have at least two numbers.")

    sorted_arr = sorted(arr, reverse=True)
    return sorted_arr[0] + sorted_arr[1]


if __name__ == "__main__":
    user_input = input("Enter numbers: ")

    if user_input.strip() == "":
        print("Error: Please enter at least two numbers.")
    else:
        try:
            arr = [int(n) for n in user_input.split()]
            print(f"Output: {sum_of_two_integers(arr)}")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Error: Only numbers are allowed. Example: 1 4 2 3 5")
            else:
                print(f"Error: {e}")
