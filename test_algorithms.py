"""Run with:  python -m unittest -v test_algorithms"""

import random
import unittest

from algorithms import ALGORITHMS, counting, insertion, merge, quick
from generator import generate
import gui

TEST_ARRAY = [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]


class Correctness(unittest.TestCase):
    def test_all_algorithms_sort_random_arrays(self):
        rng = random.Random(1)
        for name, sort_fn in ALGORITHMS.items():
            for _ in range(200):
                arr = [rng.randint(0, 50) for _ in range(rng.randint(0, 30))]
                result, _, _ = sort_fn(arr)
                self.assertEqual(result, sorted(arr), name)

    def test_input_is_never_modified(self):
        for name, sort_fn in ALGORITHMS.items():
            arr = list(TEST_ARRAY)
            sort_fn(arr)
            self.assertEqual(arr, TEST_ARRAY, name)

    def test_empty_and_single(self):
        for name, sort_fn in ALGORITHMS.items():
            self.assertEqual(sort_fn([])[0], [], name)
            self.assertEqual(sort_fn([7])[0], [7], name)


class InsertionCounts(unittest.TestCase):
    def test_sorted_is_n_minus_1(self):
        for n in (10, 1000):
            self.assertEqual(insertion.sort(generate(n, "sorted"))[1], n - 1)

    def test_reversed_is_n_choose_2(self):
        for n in (10, 1000):
            self.assertEqual(insertion.sort(generate(n, "reversed"))[1], n * (n - 1) // 2)


class MergeCounts(unittest.TestCase):
    def test_test_array(self):
        self.assertEqual(merge.sort(TEST_ARRAY)[1], 22)

    def test_n8_prints_seven_merges(self):
        self.assertEqual(len(merge.sort(generate(8, "random"))[2]), 7)

    def test_never_above_worst_case_bound(self):
        import math
        for kind in ("sorted", "reversed", "random"):
            for n in (10, 100, 1000):
                lg = math.ceil(math.log2(n))
                bound = n * lg - 2 ** lg + 1
                self.assertLessEqual(merge.sort(generate(n, kind))[1], bound)


class QuickCounts(unittest.TestCase):
    def test_sorted_and_reversed_are_quadratic_and_exact(self):
        for kind in ("sorted", "reversed"):
            for n in (10, 100, 1000):
                self.assertEqual(quick.sort(generate(n, kind))[1], n * (n + 1) // 2 - 1)

    def test_no_recursion_limit_on_big_sorted_input(self):
        arr = list(range(1, 3001))
        self.assertEqual(quick.sort(arr)[0], arr)

    def test_prints_array_after_every_partition(self):
        log = quick.sort(TEST_ARRAY)[2]
        self.assertEqual(log[0], "pivot = 38 at index 5 -> [10, 27, 15, 3, 9, 38, 82, 43, 64, 51]")


class CountingSort(unittest.TestCase):
    def test_handout_example(self):
        b, steps, log = counting.sort_counted([4, 1, 3, 4, 0, 2, 1, 4])
        self.assertEqual(b, [0, 1, 1, 2, 3, 4, 4, 4])
        self.assertIn("c = [1, 2, 1, 1, 3]", log)
        self.assertIn("s = [1, 3, 4, 5, 8]", log)
        self.assertEqual(steps, 2 * 8 + 4)          # 2n + k

    def test_makes_no_comparisons(self):
        self.assertIsNone(counting.sort([3, 1, 2])[1])

    def test_stable_order_scan_right_to_left(self):
        # equal keys keep their order: the log shows the last 4 placed first
        log = counting.sort([4, 1, 3, 4, 0, 2, 1, 4])[2]
        self.assertTrue(log[3].startswith("j=7"))


class CountingGuard(unittest.TestCase):
    def test_negative_numbers_are_refused(self):
        with self.assertRaises(ValueError):
            counting.sort([3, -1, 2])

    def test_huge_range_is_refused_not_frozen(self):
        with self.assertRaises(ValueError):
            counting.sort([1, 10 ** 9])


class GuiUsesTheRealCode(unittest.TestCase):
    """The page shows exactly what the algorithm modules return."""

    def test_run_matches_algorithm_output(self):
        arr = generate(100, "random")
        text = " ".join(str(x) for x in arr)
        for name, sort_fn in ALGORITHMS.items():
            out = gui.run_one({"algorithm": name, "array": text})
            result, comparisons, _ = sort_fn(arr)
            self.assertEqual(out["sorted"], result, name)
            self.assertEqual(out["comparisons"], comparisons, name)
            self.assertTrue(out["correct"], name)

    def test_counting_sort_reports_steps(self):
        out = gui.run_one({"algorithm": "Counting Sort", "array": "4 1 3 4 0 2 1 4"})
        self.assertIsNone(out["comparisons"])
        self.assertEqual(out["steps"], 2 * 8 + 4)

    def test_bad_input_is_a_clean_error(self):
        for bad in ({"algorithm": "Nope", "array": "3 2 1"},
                    {"algorithm": "Merge Sort", "array": ""},
                    {"algorithm": "Merge Sort", "array": "a b"},
                    {"algorithm": "Counting Sort", "array": "3 -1 2"}):
            with self.assertRaises(ValueError):
                gui.run_one(bad)

    def test_tables_match_benchmark(self):
        from benchmark import run_benchmarks
        self.assertEqual([(r["algorithm"], r["kind"], r["n"], r["comparisons"]) for r in gui.benchmark_rows()],
                         run_benchmarks())


class Animation(unittest.TestCase):
    def test_every_algorithm_ends_on_the_sorted_array(self):
        for name in ALGORITHMS:
            for arr in (TEST_ARRAY, [4, 1, 3, 4, 0, 2, 1, 4], [5], [2, 2, 2], [3, 1]):
                out = gui.run_one({"algorithm": name, "array": " ".join(map(str, arr))})
                self.assertTrue(out["animated"], (name, arr))
                self.assertEqual(out["frames"][-1]["rows"][0]["values"], sorted(arr), (name, arr))

    def test_big_array_is_not_animated(self):
        out = gui.run_one({"algorithm": "Merge Sort", "array": " ".join(map(str, range(30, 0, -1)))})
        self.assertFalse(out["animated"])
        self.assertTrue(out["correct"])


class Comparison(unittest.TestCase):
    def test_all_four_run_and_agree(self):
        c = gui.run_compare({"array": " ".join(map(str, TEST_ARRAY))})
        self.assertEqual(len(c["rows"]), 4)
        for row in c["rows"]:
            self.assertTrue(row["applicable"] and row["correct"], row["algorithm"])
        self.assertEqual(c["kind"], "random")
        self.assertEqual(c["fewest_comparisons"], "Merge Sort")      # 22 vs 25 vs 29

    def test_kind_and_pick(self):
        self.assertEqual(gui.run_compare({"array": "1 2 3 4 5"})["pick"], "Insertion Sort")
        self.assertEqual(gui.run_compare({"array": "5 4 3 2 1"})["pick"], "Merge Sort")

    def test_counting_sort_is_skipped_for_negatives(self):
        rows = gui.run_compare({"array": "3 -1 2"})["rows"]
        self.assertFalse(next(r for r in rows if r["algorithm"] == "Counting Sort")["applicable"])


if __name__ == "__main__":
    unittest.main()
