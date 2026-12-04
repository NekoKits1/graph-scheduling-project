# main.py — Nancy (issue #2) · checked by Audrey
# The loop from the subject's pseudo-code: choose a table in tables/, run every step,
# then ask for another table, without restarting the program.
#
# Must also support:  python main.py --all   (runs every table, used by the CI)
# Wrap each run in recording(path) from trace.py so traces/ gets one file per table.
# Uses only the shared functions listed in the README, section 4.

import contextlib
import importlib
import os
import sys
import traceback

from reader import read_table, display_constraint_table

TABLES_DIR = "tables"


def list_tables():
    """Return sorted list of .txt files in the tables directory."""
    if not os.path.isdir(TABLES_DIR):
        return []
    return sorted(f for f in os.listdir(TABLES_DIR) if f.endswith(".txt"))


def choose_table():
    """Display a menu and return the chosen table path, or None to quit."""
    tables = list_tables()
    if not tables:
        print("No tables found in tables/.")
        return None
    print("\nAvailable tables:")
    for i, name in enumerate(tables, 1):
        print(f"  {i}. {name}")
    print("  0. Quit")
    while True:
        try:
            choice = input("\nYour choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if choice == "0":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(tables):
            return os.path.join(TABLES_DIR, tables[int(choice) - 1])
        print("Invalid choice, try again.")


def load(module_name, *names):
    """Return the named functions of a module, or None if one is not written yet."""
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError:
        return None
    functions = [getattr(module, name, None) for name in names]
    if any(f is None for f in functions):
        return None
    return functions


def title(text, explanation):
    """Print a step title and one short line explaining it."""
    print(f"\n↪ ▶ {text} ◀")
    print("\n")
    print(f"~Little Description: {explanation}\n")


def pause(message, choices="Enter = continue, m = menu"):
    """Wait between steps in the menu; return True if the user typed m (back to the menu)."""
    if "--all" in sys.argv:
        return False
    sys.__stdout__.write(f"\n{message} [{choices}] ")  # on screen only, not in traces/
    sys.__stdout__.flush()
    try:
        answer = input().strip().lower()
    except (EOFError, KeyboardInterrupt):
        return False
    return answer == "m"


def not_ready(step):
    """Say which step is not written yet; the table stops there."""
    print(f"\n[{step} is not written yet: stopping here for this table.]")


def run_one_table(path):
    """Run every step of the scheduling analysis on one table, in order."""
    print(f"\n{'=' * 50}")
    print(f"Table: {path}")
    print(f"{'=' * 50}")

    # Step 1 — Read and display the constraint table
    try:
        tasks, n = read_table(path)
    except (OSError, ValueError, IndexError) as error:
        print(f"Cannot read this table: {error}")
        return
    title(f"Step 1 - Constraint table ({n} tasks)",
          "Each task, its duration and the tasks it must wait for.")
    display_constraint_table(tasks)
    if pause("STEP 1 COMPLETED!"):
        return "menu"

    # Step 2 — Graph with 0 and n+1, edge list, value matrix
    graph = load("graph", "build_edges", "display_edges", "build_matrix", "display_matrix")
    if graph is None:
        return not_ready("Step 2 (graph.py)")
    build_edges, display_edges, build_matrix, display_matrix = graph
    title("Step 2 - Graph and value matrix",
          f"Vertex 0 = start (α), vertex {n + 1} = end (ω). Edge A -> B = duration of A.")
    try:
        edges = build_edges(tasks, n)
    except ValueError as error:
        print(f"Invalid constraint table: {error}")
        return
    display_edges(edges, n)
    print()
    matrix = build_matrix(edges, n)
    display_matrix(matrix)
    if pause("STEP 2 COMPLETED!"):
        return "menu"

    # Step 3 — Scheduling-graph properties
    checks = load("checks", "is_scheduling_graph")
    if checks is None:
        return not_ready("Step 3 (checks.py)")
    (is_scheduling_graph,) = checks
    title("Step 3 - Is it a scheduling graph?",
          "6 rules: one entry, one exit, no cycle, and 3 rules on the weights.")
    if not is_scheduling_graph(matrix):
        print("  ↪ No ranks or calendars for this table.")
        return
    if pause("STEP 3 COMPLETED!"):
        return "menu"

    # Step 4 — Ranks
    calendar = load("calendar_calc", "compute_ranks", "earliest_dates", "latest_dates", "compute_floats")
    if calendar is None:
        return not_ready("Steps 4-5 (calendar_calc.py)")
    compute_ranks, earliest_dates, latest_dates, compute_floats = calendar
    title("Step 4 - Ranks",
          "Rank = the round in which a vertex was removed in step 3.")
    ranks = compute_ranks(matrix)
    if ranks is None:
        print("\nCycle detected: ranks cannot be computed.")
        return
    if pause("STEP 4 COMPLETED!"):
        return "menu"

    # Step 5 — Earliest dates, latest dates, floats
    title("Step 5 - Earliest dates, latest dates and floats",
          "E = earliest start, L = latest start, float = L - E.")
    earliest = earliest_dates(matrix, ranks)
    latest = latest_dates(matrix, ranks, earliest)
    floats = compute_floats(earliest, latest)
    if pause("STEP 5 COMPLETED!"):
        return "menu"

    # Step 6 — Results table and critical path(s)
    critical = load("critical", "critical_paths", "display_results")
    if critical is None:
        return not_ready("Step 6 (critical.py)")
    critical_paths, display_results = critical
    title("Step 6 - Results table and critical path(s)",
          "Critical path = the tasks with float 0: a delay on them delays the whole project.")
    display_results(tasks, ranks, earliest, latest, floats)
    critical_paths(matrix, earliest, floats)


def run_and_record(path):
    """Run one table inside recording(path) once trace.py provides it."""
    trace = load("trace", "recording")
    context = trace[0](path) if trace else contextlib.nullcontext()
    with context:
        return run_one_table(path)


def main():
    """Main loop: choose a table, run it, ask for another."""
    if "--all" in sys.argv:
        # Used by the CI: no menu, and any real error stops the program so the CI turns red.
        tables = list_tables()
        if not tables:
            print("No tables found in tables/.")
            return
        for name in tables:
            run_and_record(os.path.join(TABLES_DIR, name))
        return

    while True:
        path = choose_table()
        if path is None:
            print("Goodbye!")
            break
        result = None
        try:
            result = run_and_record(path)
        except Exception:
            print("\nUnexpected error on this table (details below). Back to the menu.")
            traceback.print_exc()
        if result != "menu":
            pause("FINISHED!", "Enter = back to the menu")


if __name__ == "__main__":
    main()