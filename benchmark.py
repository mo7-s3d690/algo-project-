from algorithms import ALGORITHMS
from generator import generate

KINDS = ("sorted", "reversed", "random")

THEORY = {
    "Insertion Sort": "best (sorted) n-1 = Θ(n); worst (reversed) n(n-1)/2 = Θ(n²)",
    "Merge Sort": "T(n) = 2T(n/2) + Θ(n) = Θ(n log n) for every input kind",
    "Quick Sort": "first-element pivot: Θ(n²) worst case; random input is typically Θ(n log n)",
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


def format_theory():
    return "\n".join(f"{name}: {description}" for name, description in THEORY.items())


if __name__ == "__main__":
    print(format_table(run_benchmarks()))
    print()
    print(format_theory())
