from algorithms import ALGORITHMS
from generator import generate, parse_input


def format_array(arr):
    if len(arr) <= 20:
        return str(arr)
    head = ", ".join(str(x) for x in arr[:8])
    tail = ", ".join(str(x) for x in arr[-5:])
    return f"[{head}, ..., {tail}] (n={len(arr)})"


def choose_algorithm():
    names = list(ALGORITHMS.keys())
    print("\nAlgorithms:")
    for idx, name in enumerate(names, 1):
        print(f"  {idx}. {name}")
    print("  0. Exit")

    choice = input("Select algorithm: ").strip()
    if choice == "0":
        return None, None
    if not choice.isdigit() or not (1 <= int(choice) <= len(names)):
        raise ValueError("Invalid algorithm choice.")

    name = names[int(choice) - 1]
    return name, ALGORITHMS[name]


def get_input_array():
    print("\nInput type:")
    print("  1. sorted")
    print("  2. reversed")
    print("  3. random")
    print("  4. manual")

    choice = input("Select input type: ").strip()
    if choice in ("1", "2", "3"):
        kind = {"1": "sorted", "2": "reversed", "3": "random"}[choice]
        raw_n = input("Enter n: ").strip()
        try:
            n = int(raw_n)
        except ValueError:
            raise ValueError("Size n must be an integer.")
        return generate(n, kind)

    if choice == "4":
        raw = input("Enter integers (space or comma separated): ")
        return parse_input(raw)

    raise ValueError("Invalid input type.")


def main():
    while True:
        try:
            name, sort_fn = choose_algorithm()
            if sort_fn is None:
                break

            arr = get_input_array()
            sorted_arr, comparisons, log_lines = sort_fn(arr)

            print(f"\n--- {name} ---")
            print("Input:      ", format_array(arr))
            print("Sorted:     ", format_array(sorted_arr))
            print("Comparisons:", "-" if comparisons is None else comparisons)

            if log_lines:
                print("Steps:")
                for line in log_lines:
                    print(" ", line)
        except (ValueError, NotImplementedError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()