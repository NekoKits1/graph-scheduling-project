import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from calendar_calc import compute_floats, compute_ranks, earliest_dates, latest_dates
from graph import build_edges, build_matrix
from reader import read_table


TABLES_DIR = Path(__file__).resolve().parents[1] / "tables"


class TestCalendarCalc(unittest.TestCase):
    def assert_calendar(self, filename, expected_ranks, expected_earliest,
                        expected_latest, expected_floats):
        """Compare each calendar result with values ordered by vertex number."""
        tasks, n = read_table(TABLES_DIR / filename)
        matrix = build_matrix(build_edges(tasks, n), n)

        with redirect_stdout(StringIO()) as output:
            ranks = compute_ranks(matrix)
            self.assertEqual(ranks, dict(enumerate(expected_ranks)))
            earliest = earliest_dates(matrix, ranks)
            latest = latest_dates(matrix, ranks, earliest)
            floats = compute_floats(earliest, latest)

        self.assertEqual(earliest, dict(enumerate(expected_earliest)))
        self.assertEqual(latest, dict(enumerate(expected_latest)))
        self.assertEqual(floats, dict(enumerate(expected_floats)))
        self.assertNotIn("Eliminating entry points", output.getvalue())

    def test_subject_example(self):
        """Reproduce every value in the subject's worked example."""
        self.assert_calendar(
            "table_01_subject_example.txt",
            [0, 1, 1, 2, 2, 3, 4],
            [0, 0, 0, 1, 2, 6, 11],
            [0, 1, 0, 8, 2, 6, 11],
            [0, 1, 0, 7, 0, 0, 0],
        )

    def test_multiple_predecessors_and_successors(self):
        """Use rank order and select the tightest constraint in each pass."""
        self.assert_calendar(
            "table_05_two_bounds.txt",
            [0, 1, 2, 2, 1, 3, 4],
            [0, 0, 4, 2, 0, 7, 9],
            [0, 2, 4, 6, 0, 7, 9],
            [0, 2, 0, 4, 0, 0, 0],
        )

    def test_zero_duration_and_lower_rank_predecessor(self):
        """Keep zero-weight edges and consider predecessors from every rank."""
        self.assert_calendar(
            "table_06_zero_duration.txt",
            [0, 1, 1, 2, 3, 4, 2, 5],
            [0, 0, 0, 2, 2, 5, 5, 8],
            [0, 0, 2, 4, 4, 5, 6, 8],
            [0, 0, 2, 2, 2, 0, 1, 0],
        )

    def test_cycle_has_no_ranks(self):
        """Return None without printing partial ranks when elimination gets stuck."""
        tasks, n = read_table(TABLES_DIR / "table_03_cycle_middle.txt")
        matrix = build_matrix(build_edges(tasks, n), n)

        with redirect_stdout(StringIO()) as output:
            self.assertIsNone(compute_ranks(matrix))

        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()