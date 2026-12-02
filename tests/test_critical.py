import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from calendar_calc import compute_floats, compute_ranks, earliest_dates, latest_dates
from critical import critical_paths, display_results
from graph import build_edges, build_matrix
from reader import read_table

TABLES_DIR = Path(__file__).resolve().parents[1] / "tables"


def solve_table(filename):
    """Read a valid table and return tasks, matrix, ranks, earliest, latest, floats."""
    tasks, n = read_table(TABLES_DIR / filename)
    matrix = build_matrix(build_edges(tasks, n), n)
    with redirect_stdout(StringIO()):
        ranks = compute_ranks(matrix)
        earliest = earliest_dates(matrix, ranks)
        latest = latest_dates(matrix, ranks, earliest)
        floats = compute_floats(earliest, latest)
    return tasks, matrix, ranks, earliest, latest, floats


class TestCriticalPaths(unittest.TestCase):
    def test_subject_example(self):
        """Return the single critical path of the subject's worked example."""
        _, matrix, _, earliest, _, floats = solve_table("table_01_subject_example.txt")
        with redirect_stdout(StringIO()) as output:
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(paths, [[0, 2, 4, 5, 6]])
        self.assertIn("Total duration: 11", output.getvalue())
        self.assertIn("0 -> 2 -> 4 -> 5 -> 6", output.getvalue())

    def test_multiple_parallel_branches(self):
        """Return both critical paths in kirolos_large.txt."""
        _, matrix, _, earliest, _, floats = solve_table("kirolos_large.txt")
        with redirect_stdout(StringIO()):
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(
            paths,
            [
                [0, 1, 3, 5, 6, 7, 9, 11, 12, 13],
                [0, 2, 4, 5, 6, 7, 9, 11, 12, 13],
            ],
        )

    def test_zero_duration_task(self):
        """Handle zero-weight edges without dropping or duplicating paths."""
        _, matrix, _, earliest, _, floats = solve_table("lea_zero_duration.txt")
        with redirect_stdout(StringIO()):
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(paths, [[0, 1, 5, 7]])

    def test_zero_float_non_tight_edge_excluded(self):
        """Exclude non-tight edges even when every vertex has zero total float."""
        _, matrix, _, earliest, _, floats = solve_table("mayer_zero_float_trap.txt")
        self.assertTrue(all(value == 0 for value in floats.values()))

        with redirect_stdout(StringIO()):
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(paths, [[0, 1, 3, 5], [0, 2, 4, 5]])

    def test_consecutive_diamonds_four_paths(self):
        """Return all four critical paths while excluding the positive-float branch."""
        _, matrix, _, earliest, _, floats = solve_table("mayer_multiple_critical.txt")
        with redirect_stdout(StringIO()) as output:
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(
            paths,
            [
                [0, 1, 3, 4, 7, 8],
                [0, 1, 3, 5, 7, 8],
                [0, 2, 3, 4, 7, 8],
                [0, 2, 3, 5, 7, 8],
            ],
        )
        self.assertIn("Total duration: 10", output.getvalue())

    def test_no_critical_path_when_start_has_nonzero_float(self):
        """Return an empty list when start or end float is non-zero."""
        matrix = [[None, 0, None], [None, None, 3], [None, None, None]]
        earliest = {0: 0, 1: 0, 2: 3}
        floats = {0: 1, 1: 1, 2: 0}
        with redirect_stdout(StringIO()) as output:
            paths = critical_paths(matrix, earliest, floats)

        self.assertEqual(paths, [])
        self.assertIn("No critical path found.", output.getvalue())


class TestDisplayResults(unittest.TestCase):
    def test_subject_example_table(self):
        """Print an aligned table with vertex, duration, rank, E, L, and float."""
        tasks, _, ranks, earliest, latest, floats = solve_table("table_01_subject_example.txt")
        with redirect_stdout(StringIO()) as output:
            display_results(tasks, ranks, earliest, latest, floats)

        lines = [line for line in output.getvalue().splitlines() if line]
        self.assertEqual(lines[0], "* Results table")
        table_lines = lines[1:]
        self.assertEqual(len(table_lines), 9)
        self.assertEqual(len(set(map(len, table_lines))), 1)
        self.assertEqual(table_lines[0].split(), ["Vertex", "Duration", "Rank", "E", "L", "Float"])
        self.assertEqual(table_lines[2].split(), ["0", "0", "0", "0", "0", "0"])
        self.assertEqual(table_lines[3].split(), ["1", "1", "1", "0", "1", "1"])
        self.assertEqual(table_lines[7].split(), ["5", "5", "3", "6", "6", "0"])
        self.assertEqual(table_lines[8].split(), ["6", "0", "4", "11", "11", "0"])

    def test_two_digit_alignment(self):
        """Keep all columns aligned when vertices and dates have two digits."""
        tasks, _, ranks, earliest, latest, floats = solve_table("kirolos_large.txt")
        with redirect_stdout(StringIO()) as output:
            display_results(tasks, ranks, earliest, latest, floats)

        table_lines = [line for line in output.getvalue().splitlines() if line][1:]
        self.assertEqual(len(table_lines), 16)
        self.assertEqual(len(set(map(len, table_lines))), 1)
        self.assertEqual(table_lines[-1].split(), ["13", "0", "9", "12", "12", "0"])


if __name__ == "__main__":
    unittest.main()
