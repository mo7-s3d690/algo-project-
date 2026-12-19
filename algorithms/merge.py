def _merge(left, right, count):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        count[0] += 1
        if left[i] <= right[j]:           # take the left item on ties (stable)
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def _sort(a, count, log, small):
    n = len(a)
    if n <= 1:
        return a
    mid = n // 2                          # split at mid = n / 2
    left = _sort(a[:mid], count, log, small)
    right = _sort(a[mid:], count, log, small)
    before = count[0]
    merged = _merge(left, right, count)
    if small:
        log.append(f"merge {left} + {right} -> {merged}  ({count[0] - before} comparison{"" if count[0] - before == 1 else "s"})")
    return merged


def sort(arr, log=True):
    # Merge sort. Returns (sorted_arr, comparisons, log_lines); arr is not modified.
    # T(n) = 2T(n/2) + Theta(n) = Theta(n log n).
    count = [0]
    lines = []
    result = _sort(list(arr), count, lines, log and len(arr) <= 20)
    return result, count[0], lines
