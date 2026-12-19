import random


def generate(n, kind, seed=42):
    # Generate an array of size n: "sorted", "reversed", or "random".
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Size n must be a positive integer.")

    kind = kind.strip().lower()
    if kind == "sorted":
        return list(range(1, n + 1))
    if kind == "reversed":
        return list(range(n, 0, -1))
    if kind == "random":
        rng = random.Random(seed)
        return [rng.randint(1, n) for _ in range(n)]

    raise ValueError(f"Unknown input kind: {kind}")


def parse_input(text):
    # Parse comma- or space-separated integers from user input.
    tokens = text.replace(",", " ").split()
    if not tokens:
        raise ValueError("Input cannot be empty.")

    result = []
    for tok in tokens:
        try:
            result.append(int(tok))
        except ValueError:
            raise ValueError(f"Invalid integer: '{tok}'")
    return result