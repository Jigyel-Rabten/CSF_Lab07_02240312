def bubble_sort_trace(arr):
    n = len(arr)
    for i in range(n):
        # Perform one pass
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        # Display the list after each pass
        print(f"Pass {i+1}: {arr}")

# Example usage
arr = [64, 34, 25, 12, 22, 11, 90]
print("Original List:", arr)
bubble_sort_trace(arr)
