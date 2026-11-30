# trace.py — Lea (issue #5) · checked by Mayer
# Saves what the program prints for one table into traces/, for Moodle.
#
# Function to write — shared name, do not rename it (README, section 4):
#   recording(table_path)   used as:  with recording(path): ...
#       everything printed inside still shows on screen AND goes to
#       traces/<table name>_trace.txt


import sys
from contextlib import contextmanager, redirect_stdout
from pathlib import Path


TRACES_DIR = Path("traces")


class _Tee:
    """Write the same text to the screen and the trace file."""

    def __init__(self, screen, trace_file):
        """Keep the two streams used for the duration of a run."""
        self.screen = screen
        self.trace_file = trace_file

    def write(self, text):
        """Copy a write to both streams and return its character count."""
        self.screen.write(text)
        return self.trace_file.write(text)

    def flush(self):
        """Flush both streams when the caller requests immediate output."""
        self.screen.flush()
        self.trace_file.flush()


@contextmanager
def recording(table_path):
    """Show standard output live and save it to traces/<table name>_trace.txt."""
    TRACES_DIR.mkdir(parents=True, exist_ok=True)
    trace_path = TRACES_DIR / f"{Path(table_path).stem}_trace.txt"

    with trace_path.open("w", encoding="utf-8", newline="") as trace_file:
        with redirect_stdout(_Tee(sys.stdout, trace_file)):
            yield
