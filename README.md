# Sorting Lab — Algorithm Project

A sorting-algorithm comparison project implementing **Insertion Sort, Merge Sort, Quick Sort, and Counting Sort**. It includes a Python command-line interface, a repeatable benchmark runner, and a browser-based visualizer.

## Requirements

- Python 3.9 or newer
- No third-party Python packages are required

## Run the project

Run the interactive command-line program:

    python main.py

Run all four algorithms against sorted, reversed, and random arrays of sizes 10, 100, and 1000:

    python benchmark.py

Open the browser-based visualizer from Python:

    python gui.py

You can also open **Sorting Lab.html** directly in a modern browser.

## Algorithms

| Algorithm | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Insertion Sort | Θ(n) | Θ(n²) | Θ(n²) | Θ(1) | Yes |
| Merge Sort | Θ(n log n) | Θ(n log n) | Θ(n log n) | Θ(n) | Yes |
| Quick Sort (first pivot) | Θ(n log n) | Θ(n log n) | Θ(n²) | Θ(log n) average; Θ(n) worst-case stack | No |
| Counting Sort | Θ(n + k) | Θ(n + k) | Θ(n + k) | Θ(n + k) | Yes |

Counting Sort is not comparison-based. Its comparison count is displayed as -; its running time depends on the input length n and value range k.

## Project structure

    algo-project-/
    ├── algorithms/
    │   ├── __init__.py
    │   ├── insertion.py
    │   ├── merge.py
    │   ├── quick.py
    │   └── counting.py
    ├── main.py
    ├── benchmark.py
    ├── generator.py
    ├── gui.py
    ├── Sorting Lab.html
    └── README.md

## Input and output

The CLI accepts generated sorted, reversed, or random integer arrays, as well as manually entered integers. Each algorithm returns:

    (sorted_array, comparison_count, log_lines)

Counting Sort returns None for the comparison count because it does not compare keys. The benchmark checks each result against Python's built-in sorted() and prints WRONG if an algorithm returns an incorrect result.

## Benchmark methodology

- The same generated array is passed to every algorithm within each benchmark case.
- Random inputs use a fixed seed (42 by default), making runs repeatable.
- The default sizes are 10, 100, and 1000.
- Inputs are tested in sorted, reversed, and random order.
- The reported comparison count follows the comparisons explicitly counted by each implementation. Quick Sort's exact count depends on the partition procedure and input; use the measured result rather than assuming a universal closed-form count.

## Team

Add the four team members' names and their implementation / testing responsibilities here before submission.
