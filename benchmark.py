import math

from algorithms import ALGORITHMS, counting
from generator import generate

KINDS = ("sorted", "reversed", "random")

THEORY = {
    "Insertion Sort": "best (sorted) n-1 = Θ(n); worst (reversed) n(n-1)/2 = Θ(n²)",
    "Merge Sort": "T(n) = 2T(n/2) + Θ(n) = Θ(n log n) for every input kind",
    "Quick Sort": "first-element pivot: sorted/reversed n(n+1)/2 - 1 = Θ(n²); random input is typically Θ(n log n)",
    "Counting Sort": "no key comparisons; Θ(n + k), where k is the value range",
}


def run_benchmarks(sizes=(10, 100, 1000), seed=42):
    """Run every algorithm on identical sorted, reversed, and random datasets."""
    rows = []
    for kind in KINDS:
        for n in sizes:
            arr = generate(n, kind, seed)
            expected = sorted(arr)
            for name, sort_fn in ALGORITHMS.items():
                result, comparisons, _ = sort_fn(list(arr))
                status = "WRONG" if result != expected else (
                    "-" if comparisons is None else comparisons
                )
                rows.append((name, kind, n, status))
    return rows


def format_table(rows):
    headers = ("algorithm", "input kind", "n", "comparisons")
    data = [headers] + [tuple(str(x) for x in row) for row in rows]
    widths = [max(len(row[col]) for row in data) for col in range(4)]
    separator = "-+-".join("-" * width for width in widths)
    output = []
    for index, row in enumerate(data):
        output.append(" | ".join(
            row[col].ljust(widths[col]) if col < 2 else row[col].rjust(widths[col])
            for col in range(4)
        ))
        if index == 0:
            output.append(separator)
    return "\n".join(output)


def expected(name, kind, n, arr):
    """Return (formula text, value) predicted by the sections for this case."""
    if name == "Insertion Sort":
        if kind == "sorted":
            return "n-1", n - 1
        if kind == "reversed":
            return "n(n-1)/2", n * (n - 1) / 2
        return "n(n-1)/4 (average)", n * (n - 1) / 4
    if name == "Merge Sort":
        lg = math.ceil(math.log2(n)) if n > 1 else 0
        return "n*ceil(log2 n) - 2^ceil(log2 n) + 1 (worst case)", n * lg - 2 ** lg + 1
    if name == "Quick Sort":
        if kind in ("sorted", "reversed"):
            return "n(n+1)/2-1 (worst case)", n * (n + 1) / 2 - 1
        return "2n*ln(n) (average)", 2 * n * math.log(n)
    k = max(arr) - min(0, min(arr))
    return "2n+k (steps)", 2 * n + k


def run_counts(sizes=(10, 100, 1000), seed=42):
    """Rows: algorithm, input kind, n, measured, formula, predicted, measured/predicted.

    Comparison sorts report comparisons; Counting Sort reports its basic steps
    (count loop + running sum + output loop) because it makes no comparisons.
    """
    rows = []
    for kind in KINDS:
        for n in sizes:
            arr = generate(n, kind, seed)
            for name, sort_fn in ALGORITHMS.items():
                if name == "Counting Sort":
                    _, measured, _ = counting.sort_counted(list(arr))
                else:
                    _, measured, _ = sort_fn(list(arr))
                formula, predicted = expected(name, kind, n, arr)
                rows.append((name, kind, n, measured, formula,
                             round(predicted), round(measured / predicted, 2)))
    return rows


def format_counts_table(rows):
    headers = ("algorithm", "input kind", "n", "measured", "theory formula", "theory value", "ratio")
    data = [headers] + [tuple(str(x) for x in row) for row in rows]
    widths = [max(len(row[col]) for row in data) for col in range(7)]
    separator = "-+-".join("-" * width for width in widths)
    output = []
    for index, row in enumerate(data):
        output.append(" | ".join(
            row[col].ljust(widths[col]) if col in (0, 1, 4) else row[col].rjust(widths[col])
            for col in range(7)
        ))
        if index == 0:
            output.append(separator)
    return "\n".join(output)


def format_theory():
    return "\n".join(f"{name}: {description}" for name, description in THEORY.items())


if __name__ == "__main__":
    print(format_table(run_benchmarks()))
    print()
    print("Measured counts next to the predicted growth (ratio close to 1 = matches):")
    print(format_counts_table(run_counts()))
    print()
    print(format_theory())
