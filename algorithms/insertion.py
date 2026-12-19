def sort(arr):
    a = list(arr)
    comparisons = 0
    log_lines = []
    record_steps = len(a) <= 20

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = key
        if record_steps:
            log_lines.append(f"Step {i} (key={key}): {a}")

    return a, comparisons, log_lines