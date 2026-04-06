def insertion_sort_rec(arr, n=None):
    if n is None:
        n = len(arr)

    if n <= 1:
        return

    insertion_sort_rec(arr, n - 1)

    last = arr[n - 1]
    j = n - 2

    while j >= 0 and arr[j] > last:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = last
