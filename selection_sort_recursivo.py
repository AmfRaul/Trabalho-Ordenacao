def selection_sort_rec(arr, start=0):
    if start >= len(arr) - 1:
        return

    min_idx = start
    for i in range(start + 1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i

    arr[start], arr[min_idx] = arr[min_idx], arr[start]

    selection_sort_rec(arr, start + 1)
