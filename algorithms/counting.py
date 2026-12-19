MAX_K = 5_000_000   # the count array has k + 1 cells; refuse a range that would freeze the computer


def sort_counted(arr, log=True):
    # Counting sort for integers 0..k, exactly as in the section.
    # Returns (sorted_arr, steps, log_lines). steps = n + k + n = 2n + k, i.e. Theta(n + k).
    a = list(arr)
    n = len(a)
    if n == 0:
        return [], 0, []
    if min(a) < 0:
        raise ValueError("Counting sort needs integers 0, 1, 2, ... (no negative numbers).")
    k = max(a)
    if k > MAX_K:
        raise ValueError(
            f"Value range k = {k:,} is too big for a count array. "
            "This is exactly the case where counting sort is a bad choice.")

    show = log and n <= 20            # print c, s and B only for small arrays
    lines = []
    steps = 0

    # Step 1: c[v] = how many times v appears.
    c = [0] * (k + 1)
    for x in a:
        c[x] += 1
        steps += 1

    # Step 2: running sum, s[v] = how many items are <= v.
    s = list(c)
    for v in range(1, k + 1):
        s[v] += s[v - 1]
        steps += 1

    if show:
        lines.append(f"A = {a}  (n={n}, k={k})")
        lines.append(f"c = {c}")
        lines.append(f"s = {s}")

    # Step 3: fill B from right to left, so equal items keep their order (stable).
    b = [0] * n
    for j in range(n - 1, -1, -1):
        s[a[j]] -= 1
        b[s[a[j]]] = a[j]
        steps += 1
        if show:
            lines.append(f"j={j}: A[j]={a[j]} -> B[{s[a[j]]}]  B = {b}")

    if show:
        lines.append(f"B = {b}")
    return b, steps, lines


def sort(arr, log=True):
    # Same contract as the comparison sorts: (sorted_arr, comparisons, log_lines).
    # Counting sort never compares two items, so comparisons is None.
    b, _, lines = sort_counted(arr, log)
    return b, None, lines
