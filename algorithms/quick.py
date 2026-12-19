import sys

# Sorted input makes the recursion n levels deep, and Python stops at 1000 by default.
sys.setrecursionlimit(10000)


def partition(a, low, high, count):
    pivot = a[low]                    # pivot = first element
    i = low + 1
    j = high
    while True:
        while i <= high:              # move i right until a[i] >= pivot
            count[0] += 1
            if a[i] >= pivot:
                break
            i += 1
        while j > low:                # move j left until a[j] <= pivot
            count[0] += 1
            if a[j] <= pivot:
                break
            j -= 1
        if i >= j:                    # the pointers met: stop
            break
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
    a[low], a[j] = a[j], a[low]       # put the pivot in its final place
    return j


def quick_sort(a, low, high, count, log):
    if low >= high:
        return
    pivot = a[low]
    p = partition(a, low, high, count)
    if log is not None:
        log.append(f"pivot = {pivot} at index {p} -> {a}")
    quick_sort(a, low, p - 1, count, log)
    quick_sort(a, p + 1, high, count, log)


def sort(arr, log=True):
    # Quick sort, pivot = first element. Returns (sorted_arr, comparisons, log_lines).
    a = list(arr)                     # copy: never modify the original
    count = [0]
    lines = [] if log and len(a) <= 20 else None    # print the array after each partition (small n only)
    quick_sort(a, 0, len(a) - 1, count, lines)
    return a, count[0], lines or []
