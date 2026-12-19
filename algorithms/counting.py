def sort(arr):
    # Counting sort: log c, s, B arrays; return None for comparisons.
    # Return (sorted_arr, None, log_lines) without modifying arr.
    a = list(arr)
    n = len(a)
    log_lines = []
    if n == 0:
        return [], None, log_lines

    record_steps = n <= 20

    # Values are 0..k as in the section. Negative numbers are shifted up by
    # `lo` so they still map to valid indexes (for non-negative input lo = 0).
    lo = min(0, min(a))
    k = max(a) - lo

    if record_steps:
        log_lines.append(f"A = {a}  (n={n}, k={k})")
        if lo:
            log_lines.append(f"shift = {-lo} (negative values moved up so indexes start at 0)")

    # Step 1: count c[v] = how many times v appears.
    c = [0] * (k + 1)
    for x in a:
        c[x - lo] += 1
    if record_steps:
        log_lines.append(f"c = {c}")

    # Step 2: running sum s[v] = number of items <= v
    # (= position just after the last v in the output).
    s = list(c)
    for v in range(1, k + 1):
        s[v] += s[v - 1]
    if record_steps:
        log_lines.append(f"s = {s}")

    # Step 3: build B, scanning A from right to left so equal items keep order (stable).
    b = [0] * n
    for j in range(n - 1, -1, -1):
        v = a[j] - lo
        s[v] -= 1
        b[s[v]] = a[j]
        if record_steps:
            log_lines.append(f"j={j}: A[j]={a[j]} -> B[{s[v]}]  B = {b}")

    if record_steps:
        log_lines.append(f"B = {b}")

    return b, None, log_lines
