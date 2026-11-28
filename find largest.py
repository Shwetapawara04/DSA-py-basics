def find_largest(arr):
    largest = arr[0]

    for num in arr:
        if num > largest:
            largest = num

    return largest


numbers = [25, 78, 12, 90, 45, 63]

print("Array:", numbers)

result = find_largest(numbers)

print("Largest Element:", result)
