def reverse_array(arr):
    reversed_arr = []

    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])

    return reversed_arr


numbers = [10, 20, 30, 40, 50]

print("Original Array:", numbers)

result = reverse_array(numbers)

print("Reversed Array:", result)
