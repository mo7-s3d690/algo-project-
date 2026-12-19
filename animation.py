"""Turn what an algorithm PRINTED (its log lines) into animation frames, and explain it.

Nothing is sorted or counted here. Every frame is read from the log lines that the
algorithm itself returned, so the animation always shows what the Python code did.

A frame is:  {"text": what happens in this step,
              "rows": [{"name": ..., "values": [...], "status": [...]}],
              "log":  index of the log line this frame comes from (or None)}
status of a bar: "idle" (grey), "active" (the item being worked on), "placed" (final / sorted)
A value of None is an empty slot (counting sort's B before it is filled).
"""
import ast
import re

MAX_ANIMATED = 20          # the algorithms only print their steps up to this size
LIST = re.compile(r"\[[^\[\]]*\]")


def _lists(text):
    return [ast.literal_eval(m) for m in LIST.findall(text)]


def _row(name, values, status=None):
    return {"name": name, "values": list(values), "status": status or ["idle"] * len(values)}


def _frame(text, rows, log=None):
    return {"text": text, "rows": rows, "log": log}


def _done(result, name="A"):
    return _frame("Done. The array is sorted.", [_row(name, result, ["placed"] * len(result))])


def _insertion(arr, result, log):
    n = len(arr)
    frames = [_frame("Start. The first item alone is already sorted.",
                     [_row("A", arr, ["placed"] + ["idle"] * (n - 1))])]
    for k, line in enumerate(log):
        i = int(re.match(r"i=(\d+)", line).group(1))
        key = re.search(r"insert (-?\d+)", line).group(1)
        status = ["placed"] * (i + 1) + ["idle"] * (n - i - 1)
        frames.append(_frame(
            f"i={i}: take {key} and move it left past every bigger item. "
            f"The first {i + 1} items are sorted now.",
            [_row("A", _lists(line)[0], status)], k))
    return frames + [_done(result)]


def _merge(arr, result, log):
    runs = [[x] for x in arr]          # at the start every item is a sorted run of length 1
    frames = [_frame("Start. Every item is a sorted run of length 1.", [_row("A", arr)])]
    for k, line in enumerate(log):
        left, right, merged = _lists(line)
        comparisons = re.search(r"\((\d+) comparison", line).group(1)
        for i in range(len(runs) - 1):               # find the two neighbouring runs
            if runs[i] == left and runs[i + 1] == right:
                break
        else:
            continue
        runs[i:i + 2] = [merged]
        start = sum(len(r) for r in runs[:i])
        values = [v for r in runs for v in r]
        status = ["idle"] * len(values)
        for t in range(start, start + len(merged)):
            status[t] = "active"
        frames.append(_frame(
            f"Merge {left} and {right}: compare the front items and take the smaller one "
            f"(the left one on ties). {comparisons} comparison(s) -> {merged}",
            [_row("A", values, status)], k))
    return frames + [_done(result)]


def _quick(arr, result, log):
    placed = set()
    frames = [_frame("Start. The pivot is always the first item of the range.", [_row("A", arr)])]
    for k, line in enumerate(log):
        pivot, p = re.match(r"pivot = (-?\d+) at index (\d+) ->", line).groups()
        p = int(p)
        values = _lists(line)[0]
        status = ["placed" if i in placed else "idle" for i in range(len(values))]
        status[p] = "active"
        placed.add(p)
        frames.append(_frame(
            f"Pivot {pivot} goes to index {p}. Smaller items are on its left, "
            f"bigger or equal items on its right. It never moves again.",
            [_row("A", values, status)], k))
    return frames + [_done(result)]


def _counting(arr, result, log):
    a = _lists(log[0])[0]
    c = _lists(log[1])[0]
    s = _lists(log[2])[0]
    n = len(a)
    frames = [
        _frame("Start. The values are 0..k, so we can use them as indexes.", [_row("A", a)], 0),
        _frame("Step 1: c[v] = how many times the value v appears in A.",
               [_row("A", a), _row("c (index = value)", c)], 1),
        _frame("Step 2: running sum. s[v] = how many items are <= v, "
               "which is the place just after the last v in B.",
               [_row("A", a), _row("s (index = value)", s)], 2),
    ]
    filled = set()
    for k, line in enumerate(log[3:-1], start=3):
        j, v, pos = map(int, re.match(r"j=(\d+): A\[j\]=(-?\d+) -> B\[(\d+)\]", line).groups())
        b = ast.literal_eval(line.split("B = ")[1])
        filled.add(pos)
        a_status = ["idle"] * n
        a_status[j] = "active"
        b_status = ["placed" if i in filled else "idle" for i in range(n)]
        b_status[pos] = "active"
        frames.append(_frame(
            f"Step 3, j={j}: take A[{j}]={v}. Lower s[{v}] by 1, so it goes to B[{pos}]. "
            f"Scanning from right to left keeps equal items in their order (stable).",
            [_row("A", a, a_status),
             _row("B", [b[i] if i in filled else None for i in range(n)], b_status)], k))
    return frames + [_frame("Done. B holds the sorted array.",
                            [_row("B", result, ["placed"] * n)], len(log) - 1)]


BUILDERS = {"Insertion Sort": _insertion, "Merge Sort": _merge,
            "Quick Sort": _quick, "Counting Sort": _counting}


def build_frames(name, arr, result, log):
    """Frames for the animation, or [] when the array is too big to be printed."""
    if not arr or len(arr) > MAX_ANIMATED:
        return []
    if name == "Counting Sort" and not log:
        return []
    return BUILDERS[name](arr, result, log)


def explain(name, arr, comparisons, steps):
    """Plain sentences about what happened in the backend, with this run's numbers."""
    n = len(arr)
    if name == "Insertion Sort":
        return [
            "Insertion sort goes through the array from the 2nd item to the last. "
            "Each item is compared with the sorted part on its left and moved into its place.",
            f"It made {comparisons} comparisons for n = {n}.",
            f"Best case (sorted input): n - 1 = {n - 1} comparisons, Θ(n). "
            f"Worst case (reversed input): n(n-1)/2 = {n * (n - 1) // 2} comparisons, Θ(n²).",
        ]
    if name == "Merge Sort":
        return [
            "Merge sort splits the array at mid = n / 2, sorts both halves the same way, "
            "then merges them. Merging compares the front items and takes the smaller one "
            "(the left one on ties).",
            f"It made {comparisons} comparisons for n = {n}.",
            "Recurrence: T(n) = 2T(n/2) + Θ(n), which gives Θ(n log n) for every kind of input.",
        ]
    if name == "Quick Sort":
        return [
            "Quick sort takes the first item as the pivot, partitions the range so smaller items "
            "are on the left and bigger ones on the right, puts the pivot in its final place, "
            "and repeats on both sides.",
            f"It made {comparisons} comparisons for n = {n}.",
            f"Slow case: sorted or reversed input. The pivot is then the smallest or the biggest "
            f"item, one side is empty, and the cost is n(n+1)/2 - 1 = {n * (n + 1) // 2 - 1} "
            f"comparisons, Θ(n²). On random input it is about Θ(n log n).",
        ]
    k = max(arr)
    return [
        "Counting sort never compares two items. It counts how often each value appears (c), "
        "turns the counts into a running sum (s), and uses s to put every item straight into "
        "its place in B.",
        f"It did {steps} basic steps: n (count) + k (running sum) + n (output) = "
        f"{n} + {k} + {n}, where k = {k} is the biggest value.",
        "Cost: Θ(n + k). It is fast when k is small, and a bad choice when k is much bigger than n.",
    ]
