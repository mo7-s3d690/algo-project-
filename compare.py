"""Run one array through all four algorithms and compare them.

Every number comes from calling the real algorithms in algorithms/.
"""
import time

from algorithms import ALGORITHMS, counting
from benchmark import expected

# What the sections / the handout say to pick for each kind of input.
PICK = {
    "sorted": ("Insertion Sort",
               "Only n - 1 comparisons and no extra memory. Quick sort with the first item as pivot "
               "is the worst choice here."),
    "reversed": ("Merge Sort",
                 "Insertion sort needs n(n-1)/2 comparisons and quick sort is Θ(n²). "
                 "Merge sort still costs about n log n."),
    "random": ("Merge Sort",
               "Guaranteed Θ(n log n). Quick sort is close and works in place, "
               "but has no guarantee with a first-item pivot."),
}


def input_kind(arr):
    if arr == sorted(arr):
        return "sorted"
    if arr == sorted(arr, reverse=True):
        return "reversed"
    return "random"


def time_one(sort_fn, arr):
    """Best time of a few runs, in seconds. Printing of steps is switched off."""
    start = time.perf_counter()
    sort_fn(list(arr), log=False)
    best = time.perf_counter() - start
    for _ in range(int(min(200, 0.02 / best)) if best > 0 else 200):
        start = time.perf_counter()
        sort_fn(list(arr), log=False)
        best = min(best, time.perf_counter() - start)
    return best


def compare_all(arr):
    n = len(arr)
    kind = input_kind(arr)
    rows = []
    for name, sort_fn in ALGORITHMS.items():
        try:
            result, comparisons, _ = sort_fn(list(arr), log=False)
        except ValueError as err:                    # counting sort with negatives or a huge k
            rows.append({"algorithm": name, "applicable": False, "reason": str(err)})
            continue
        steps = counting.sort_counted(list(arr), log=False)[1] if comparisons is None else None
        formula, predicted = expected(name, kind, n, arr)
        work = steps if comparisons is None else comparisons
        rows.append({
            "algorithm": name, "applicable": True, "output": result,
            "correct": result == sorted(arr),
            "comparisons": comparisons, "steps": steps,
            "seconds": time_one(sort_fn, arr),
            "formula": formula, "predicted": round(predicted),
            "ratio": round(work / predicted, 2) if predicted else None,
        })

    ok = [r for r in rows if r["applicable"] and r["correct"]]
    fastest = min(ok, key=lambda r: r["seconds"])["algorithm"]
    comparing = [r for r in ok if r["comparisons"] is not None]
    fewest = min(comparing, key=lambda r: r["comparisons"])
    pick, why = PICK[kind]

    timing = (f"Fastest here: {fastest}. With small arrays the times are tiny and change from run to "
              f"run, so use the counts as the fair comparison.")
    if fastest != fewest["algorithm"]:
        timing += (f" {fastest} is fastest even though {fewest['algorithm']} compares less: "
                   f"a comparison is cheap, and copying and extra work also cost time.")
    notes = [
        f"Your array has {n} items and looks {kind}.",
        timing,
        f"Fewest comparisons: {fewest['algorithm']} with {fewest['comparisons']}.",
        f"Our pick for {kind} input: {pick}. {why}",
    ]
    cs = next((r for r in ok if r["algorithm"] == "Counting Sort"), None)
    if cs is not None:
        k = max(arr)
        if k <= n:
            notes.append(f"Counting sort needs {cs['steps']} basic steps (2n + k, k = {k}). "
                         f"Because k is not bigger than n, it is a good choice here.")
        else:
            notes.append(f"Counting sort needs {cs['steps']} basic steps (2n + k, k = {k}). "
                         f"k is bigger than n, so it is a bad choice for this array.")
    else:
        notes.append("Counting sort can not run here: it needs integers 0..k with k not too big.")
    return {"n": n, "kind": kind, "rows": rows, "fastest": fastest,
            "fewest_comparisons": fewest["algorithm"], "pick": pick, "notes": notes}
