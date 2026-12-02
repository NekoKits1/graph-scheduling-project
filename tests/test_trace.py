import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from trace import recording


class TestRecording(unittest.TestCase):
    def setUp(self):
        """Give each test its own output directory."""
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.traces = Path(temp.name) / "traces"
        directory_patch = patch("trace.TRACES_DIR", self.traces)
        directory_patch.start()
        self.addCleanup(directory_patch.stop)

    def test_console_and_file_match(self):
        """Copy every write, including Unicode and custom line endings."""
        screen = StringIO()
        with redirect_stdout(screen):
            with recording(Path("tables") / "table_01.txt"):
                print("α", "ω", sep=" → ", end=" | ", flush=True)
                self.assertEqual(screen.getvalue(), "α → ω | ")
                print("duration 11")

        trace = self.traces / "table_01_trace.txt"
        self.assertEqual(trace.read_text(encoding="utf-8"), "α → ω | duration 11\n")
        self.assertEqual(trace.read_text(encoding="utf-8"), screen.getvalue())

    def test_one_trace_per_table(self):
        """Keep different tables in their own files."""
        with redirect_stdout(StringIO()):
            with recording("table_01.txt"):
                print("first")
            with recording("table_02.txt"):
                print("second")

        self.assertEqual((self.traces / "table_01_trace.txt").read_text(), "first\n")
        self.assertEqual((self.traces / "table_02_trace.txt").read_text(), "second\n")

    def test_rerun_replaces_previous_trace(self):
        """Keep the most recent run when the same table is selected again."""
        with redirect_stdout(StringIO()):
            with recording("table_repeat.txt"):
                print("first run")
            with recording("table_repeat.txt"):
                print("second run")

        path = self.traces / "table_repeat_trace.txt"
        self.assertEqual(path.read_text(encoding="utf-8"), "second run\n")

    def test_restores_output_on_error(self):
        """Preserve the partial trace and restore standard output after an exception."""
        screen = StringIO()
        with redirect_stdout(screen):
            with self.assertRaisesRegex(RuntimeError, "test error"):
                with recording("table_error.txt"):
                    print("inside recording")
                    raise RuntimeError("test error")
            print("after recording")

        path = self.traces / "table_error_trace.txt"
        self.assertEqual(path.read_text(encoding="utf-8"), "inside recording\n")
        self.assertEqual(screen.getvalue(), "inside recording\nafter recording\n")


if __name__ == "__main__":
    unittest.main()
