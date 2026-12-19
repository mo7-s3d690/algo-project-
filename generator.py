import random


def generate(n, kind="random", seed=42):
    """Return a list of n integers: 'sorted', 'reversed' or 'random'."""
    if n < 0:
        raise ValueError("Size n must not be negative.")
    if kind == "sorted":
        return list(range(1, n + 1))
    if kind == "reversed":
        return list(range(n, 0, -1))
    if kind == "random":
        rng = random.Random(seed)
        return [rng.randint(1, n) for _ in range(n)]
    raise ValueError(f"Unknown input kind: {kind!r}")


def parse_input(text):
    """Parse integers separated by spaces and/or commas."""
    parts = text.replace(",", " ").split()
    if not parts:
        raise ValueError("Enter at least one integer.")
    try:
        return [int(p) for p in parts]
    except ValueError:
        raise ValueError("Only integers are allowed (e.g. 5 3 8, 1).")
