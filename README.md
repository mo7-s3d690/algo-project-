# Sorting Lab — Algorithm Project

A sorting-algorithm comparison project implementing **Insertion Sort, Merge Sort, Quick Sort, and Counting Sort**. It includes a Python command-line interface, a repeatable benchmark runner, and a browser-based visualizer.

## Requirements

- Python 3.12 or newer (`merge.py` uses an f-string that older versions reject)
- No third-party Python packages are required

## Run the project

Run the interactive command-line program:

    python main.py

Run all four algorithms against sorted, reversed, and random arrays of sizes 10, 100, and 1000:

    python benchmark.py

Run the unit tests:

    python -m unittest -v test_algorithms

Open the browser GUI (starts a small local server and opens your browser):

    python gui.py

The GUI is connected to the Python code. `Sorting Lab.html` does no sorting, counting or timing itself: it sends your choice to `gui.py`, which calls the same functions as `main.py`, `benchmark.py` and the tests. Opening the HTML file by double-click does not work; start it with `python gui.py`.

How to use it:

1. Choose an algorithm and type an array (or press an example chip).
2. **Run** sends them to the chosen algorithm. The page animates the steps that algorithm printed and explains what happened in the backend.
3. **Comparison** sends the same array to all four algorithms and shows output, comparisons, basic steps, time and the formula from the sections, then says which is fastest, which makes the fewest comparisons, and which one we would pick. Below it are the general results table and the counts table for n = 10, 100, 1000.

The animation is drawn for arrays of up to 20 numbers (the algorithms print their steps only up to that size). For bigger arrays you still get the output, the counts and the comparison.

## Algorithms

| Algorithm | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Insertion Sort | Θ(n) | Θ(n²) | Θ(n²) | Θ(1) | Yes |
| Merge Sort | Θ(n log n) | Θ(n log n) | Θ(n log n) | Θ(n) | Yes |
| Quick Sort (first pivot) | Θ(n log n) | Θ(n log n) | Θ(n²) | Θ(log n) average; Θ(n) worst-case stack | No |
| Counting Sort | Θ(n + k) | Θ(n + k) | Θ(n + k) | Θ(n + k) | Yes |

Counting Sort is not comparison-based. Its comparison count is displayed as -; its running time depends on the input length n and value range k.

## Project structure

    algo-project/
    ├── algorithms/
    │   ├── __init__.py
    │   ├── insertion.py
    │   ├── merge.py
    │   ├── quick.py
    │   └── counting.py
    ├── main.py
    ├── benchmark.py
    ├── generator.py
    ├── animation.py
    ├── compare.py
    ├── gui.py
    ├── test_algorithms.py
    ├── REPORT.md
    ├── Sorting Lab.html
    └── README.md

## Input and output

The GUI has three views: run one sort, the results table, and the counts-vs-theory table. They show the same numbers as the terminal.

Menu option 5 prints the results table (algorithm, input kind, n, comparisons) and option 6 prints the counts table with the predicted Θ value and the measured/predicted ratio (for Merge Sort the predicted value is the worst-case bound, so its ratio is at most 1).

The CLI accepts generated sorted, reversed, or random integer arrays, as well as manually entered integers. Each algorithm returns:

    (sorted_array, comparison_count, log_lines)

Counting Sort returns None for the comparison count because it does not compare keys; `counting.sort_counted` returns its step count (2n + k) instead. The benchmark checks each result against Python's built-in sorted() and prints WRONG if an algorithm returns an incorrect result.

## Benchmark methodology

- The same generated array is passed to every algorithm within each benchmark case.
- Random inputs use a fixed seed (42 by default), making runs repeatable.
- The default sizes are 10, 100, and 1000.
- Inputs are tested in sorted, reversed, and random order.
- The reported comparison count follows the comparisons explicitly counted by each implementation. With the first element as pivot, Quick Sort on sorted or reversed input makes exactly n(n+1)/2 − 1 comparisons.

## GUI interface (for reference)

| Request | Answer |
|---|---|
| `GET /api/info` | algorithm names and Θ text |
| `POST /api/run` `{algorithm, array}` | output, comparisons, steps, log, animation frames, explanation |
| `POST /api/compare` `{array}` | all four algorithms on the same array: counts, times, formulas, notes |
| `GET /api/benchmark` | rows: algorithm, input kind, n, comparisons |
| `GET /api/counts` | rows: measured, formula, predicted, ratio |

`animation.py` builds the animation frames from the log lines the algorithms return, and `compare.py` runs the four algorithms for the Comparison button. Neither contains a sorting algorithm.

Counting Sort takes integers 0..k as in the section; it refuses negative numbers and a range k above 5,000,000 with a clear message instead of freezing. Each algorithm accepts `log=False` to skip step printing, which the timing uses.

## Team

| Member | Student ID |
|---|---|
| Ahmed Mostafa Ahmed | 2401241414 |
| Fares Mohamed Ahmed | 2401247810 |
| Zeyad Mohamed Sabry | 2401242765 |
| Mohamed Saad Ibrahim | 2401249732 |


Algorithm owners (each member defends the code of their own algorithm):

| Algorithm | Owner |
|---|---|
| Insertion Sort | Faris |
| Merge Sort | Ahmed TEA |
| Quick Sort | zyzo |
| Counting Sort | m7md s3d |

The shared work (input, menu, results table, GUI, tests) was done by the whole team.
