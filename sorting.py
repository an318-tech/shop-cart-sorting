def bubble_sort_by_price(items, ascending=True):
    arr = items[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if (ascending and arr[j].price > arr[j + 1].price) or \
               (not ascending and arr[j].price < arr[j + 1].price):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
