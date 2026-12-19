from algorithms import ALGORITHMS
from generator import generate

KINDS = ("sorted", "reversed", "random")

# Theory from the sections, used for the counts table in the report.
THEORY = {
    "Insertion Sort": "best (sorted) n-1 = Θ(n); worst (reversed) n(n-1)/2 = Θ(n²)",
    "Merge Sort": "T(n) = 2T(n/2) + Θ(n) = Θ(n log n) for every input kind",
    "Quick Sort": "pivot = first element: sorted/reversed Θ(n²); random ~ Θ(n log n)",
    "Counting Sort": "no comparisons; Θ(n + k)",
}


def run_benchmarks(sizes=(10, 100, 1000), seed=42):
    # Run all algorithms on sorted, reversed, and random inputs.
    # Return list of (algorithm, input_kind, n, comparisons) rows; use "-" for Counting sort.
    rows = []
    for name, sort_fn in ALGORITHMS.items():
        for kind in KINDS:
            for n in sizes:
                arr = generate(n, kind, seed)
                try:
                    result, comparisons, _ = sort_fn(list(arr))
                except NotImplementedError:
                    rows.append((name, kind, n, "n/a"))
                    continue
                if result != sorted(arr):
                    rows.append((name, kind, n, "WRONG"))
                    continue
                rows.append((name, kind, n, "-" if comparisons is None else comparisons))
    return rows


def format_table(rows):
    # Plain-text table: algorithm | input kind | n | comparisons.
    headers = ("algorithm", "input kind", "n", "comparisons")
    data = [headers] + [tuple(str(x) for x in r) for r in rows]
    widths = [max(len(r[c]) for r in data) for c in range(4)]
    line = "-+-".join("-" * w for w in widths)
    out = []
    for idx, r in enumerate(data):
        out.append(" | ".join(r[c].ljust(widths[c]) if c < 2 else r[c].rjust(widths[c])
                              for c in range(4)))
        if idx == 0:
            out.append(line)
    return "\n".join(out)


def format_theory():
    return "\n".join(f"{name}: {text}" for name, text in THEORY.items())


if __name__ == "__main__":
    print(format_table(run_benchmarks()))
    print()
    print(format_theory())
