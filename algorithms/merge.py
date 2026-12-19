def sort(arr):
    # Merge sort: split at mid = len // 2, take left on ties.
    # Return (sorted_arr, comparisons, log_lines) without modifying arr.
    a = list(arr)
    log_lines = []
    record_steps = len(a) <= 20
    comparisons = 0

    def merge(left, right):
        nonlocal comparisons
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]:  # tie -> take the left item
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def merge_sort(part):
        if len(part) <= 1:
            return part
        mid = len(part) // 2
        left = merge_sort(part[:mid])
        right = merge_sort(part[mid:])
        merged = merge(left, right)
        if record_steps:
            log_lines.append(f"Merge {left} + {right} -> {merged}")
        return merged

    result = merge_sort(a)
    return result, comparisons, log_lines
