from algorithms import ALGORITHMS
from benchmark import format_counts_table, format_table, run_benchmarks, run_counts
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
    print("  5. Run all algorithms (sorted, reversed, random; n=10,100,1000)")
    print("  6. Counts table: measured vs theory (n=10,100,1000)")
    print("  0. Exit")
    choice = input("Select option: ").strip()
    if choice == "0":
        return None, None
    if choice == "5":
        return "ALL", None
    if choice == "6":
        return "COUNTS", None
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
        try:
            n = int(input("Enter n: ").strip())
        except ValueError:
            raise ValueError("Size n must be an integer.")
        return generate(n, kind)
    if choice == "4":
        return parse_input(input("Enter integers (space or comma separated): "))
    raise ValueError("Invalid input type.")


def run_one(name, sort_fn, arr):
    sorted_arr, comparisons, log_lines = sort_fn(arr)
    print(f"\n--- {name} ---")
    print("Input:      ", format_array(arr))
    print("Sorted:     ", format_array(sorted_arr))
    print("Comparisons:", "-" if comparisons is None else comparisons)
    if log_lines:
        print("Steps:")
        for line in log_lines:
            print(" ", line)


def main():
    while True:
        try:
            name, sort_fn = choose_algorithm()
            if name is None:
                break
            if name == "ALL":
                print("\nRunning all four algorithms on the same generated datasets...")
                print(format_table(run_benchmarks()))
                continue
            if name == "COUNTS":
                print(format_counts_table(run_counts()))
                continue
            run_one(name, sort_fn, get_input_array())
        except (ValueError, NotImplementedError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
