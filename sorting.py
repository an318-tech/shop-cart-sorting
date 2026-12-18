def bubble_sort(items, key=lambda x: x, reverse=False):
    arr = items[:]
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            a = key(arr[j])
            b = key(arr[j + 1])

            # Если reverse=False (по возрастанию) — меняем, когда a > b
            # Если reverse=True (по убыванию) — меняем, когда a < b
            if (a > b and not reverse) or (a < b and reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
