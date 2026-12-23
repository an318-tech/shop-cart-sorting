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

def insertion_sort(items, key=lambda x: x, reverse=False):
    arr = items[:]
    n = len(arr)

    for i in range(1, n):
        current = arr[i]
        current_key = key(current)
        j = i - 1

        # Двигаем элементы, пока они «больше» текущего (или «меньше», если reverse=True)
        while j >= 0:
            a = key(arr[j])
            if (a > current_key and not reverse) or (a < current_key and reverse):
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = current

    return arr

def quick_sort(items, key=lambda x: x, reverse=False):
    arr = items[:]

    # Базовый случай
    if len(arr) <= 1:
        return arr

    # Опора
    pivot = arr[0]
    pivot_key = key(pivot)

    lesser = []
    greater = []
    equal = []

    for item in arr[1:]:
        item_key = key(item)
        if (item_key < pivot_key and not reverse) or (item_key > pivot_key and reverse):
            lesser.append(item)
        elif item_key == pivot_key:
            equal.append(item)
        else:
            greater.append(item)
    return (quick_sort(lesser, key, reverse) + [pivot] + equal + quick_sort(greater, key, reverse))


def merge_sort(items, key=lambda x: x, reverse=False):
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)
    return _merge(left, right, key, reverse)


def _merge(left, right, key, reverse):
    i = j = 0
    merged = []

    while i < len(left) and j < len(right):
        a, b = key(left[i]), key(right[j])
        take_left = (b <= a) if reverse else (a <= b)
        if take_left:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
