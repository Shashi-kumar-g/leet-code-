def quicksort(arr, low, high):
    # DIVIDE
    if low < high:
        pi = partition(arr, low, high)

        quicksort(arr, low, pi - 1)
        quicksort(arr, pi + 1, high)


def partition(arr, low, high):
    pivot = arr[high]

    left = low
    right = high - 1

    while left <= right:

        while left <= right and arr[left] <= pivot:
            left += 1

        while right >= left and arr[right] >= pivot:
            right -= 1

        if left <= right:
            arr[left], arr[right] = arr[right], arr[left]

    arr[left], arr[high] = arr[high], arr[left]

    return left


arr = [10, 3, 4, 6, 2, 5, 7, 8, 9, 1]

quicksort(arr, 0, len(arr) - 1)

print(arr)