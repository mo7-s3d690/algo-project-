def sort(arr, log=True):
    # Insertion sort. Returns (sorted_arr, comparisons, log_lines); arr is not modified.
    # Sorted input: n-1 comparisons. Reversed input: n(n-1)/2 comparisons.
    a = list(arr)
    count = 0
    lines = []
    small = log and len(a) <= 20     # print the array only for small n
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            count += 1                    # one comparison a[j] > key
            if a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = key
        if small:
            lines.append(f"i={i}: insert {key} -> {a}")
    return a, count, lines
