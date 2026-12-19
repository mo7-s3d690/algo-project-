import sys
sys.setrecursionlimit(5000)   # sorted input at n=1000 needs deep recursion


def partition(a, low, high, count):
    pivot = a[low]                    # pivot = first element
    i = low
    j = high + 1
    while True:
        i += 1
        while i <= high:              # move i right while a[i] < pivot
            count[0] += 1
            if a[i] >= pivot:
                break
            i += 1
        j -= 1
        while j > low:                # move j left while a[j] > pivot
            count[0] += 1
            if a[j] <= pivot:
                break
            j -= 1
        if i >= j:
            break
        a[i], a[j] = a[j], a[i]
    a[low], a[j] = a[j], a[low]       # put pivot in its final place
    return j


def quick_sort(a, low, high, count, log):
    if low < high:
        pivot = a[low]
        p = partition(a, low, high, count)
        if len(a) <= 20:              # print the array only when it is small
            log.append(f"pivot = {pivot} -> {a}")
        else:
            log.append(f"pivot = {pivot}, range [{low}..{high}]")
        quick_sort(a, low, p - 1, count, log)
        quick_sort(a, p + 1, high, count, log)


def sort(arr):
    a = list(arr)                     # copy: never modify the original
    count = [0]
    log = []
    quick_sort(a, 0, len(a) - 1, count, log)
    return a, count[0], log
