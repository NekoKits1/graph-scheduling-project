# critical.py — Mayer (issue #6) · checked by Nancy
# Critical paths and the final results table, each with its trace.
#
# Functions to write — shared names, do not rename them (README, section 4):
#   critical_paths(matrix, earliest, floats)                  -> critical_paths (all of them)
#   display_results(tasks, ranks, earliest, latest, floats)   -> prints one aligned table

from graph import successors


def _collect_critical_paths(matrix, earliest, floats, vertex, end, path, paths):
    """Explore tight zero-float paths from vertex to end and append them to paths."""
    if vertex == end:
        paths.append(list(path))
        return

    for nxt in successors(matrix, vertex):
        if (
            nxt not in path
            and floats.get(nxt) == 0
            and earliest[vertex] + matrix[vertex][nxt] == earliest[nxt]
        ):
            path.append(nxt)
            _collect_critical_paths(matrix, earliest, floats, nxt, end, path, paths)
            path.pop()


def critical_paths(matrix, earliest, floats):
    """Return and print all critical paths from start (0) to end (n + 1)."""
    print("\n▶ Critical path(s)\n")
    if not matrix:
        print("No critical path found.")
        return []

    end = len(matrix) - 1
    if floats.get(0) != 0 or floats.get(end) != 0:
        print("No critical path found.")
        return []

    paths = []
    _collect_critical_paths(matrix, earliest, floats, 0, end, [0], paths)

    if not paths:
        print("No critical path found.")
        return []

    print(f"Total duration: {earliest[end]}")
    for path in paths:
        print(" -> ".join(str(vertex) for vertex in path))

    return paths


def display_results(tasks, ranks, earliest, latest, floats):
    """Print one aligned results table with vertex, duration, rank, E, L, and float."""
    headers = ("Vertex", "Duration", "Rank", "E", "L", "Float")
    rows = []
    for vertex in sorted(ranks):
        duration = tasks[vertex]["duration"] if vertex in tasks else 0
        rows.append((
            vertex,
            duration,
            ranks[vertex],
            earliest[vertex],
            latest[vertex],
            floats[vertex],
        ))

    widths = [
        max([len(headers[col])] + [len(str(row[col])) for row in rows])
        for col in range(len(headers))
    ]

    print("\n▶ Results table\n")
    header_line = "  ".join(f"{headers[col]:>{widths[col]}}" for col in range(len(headers)))
    print(header_line)
    print("-" * len(header_line))
    for row in rows:
        print("  ".join(f"{row[col]:>{widths[col]}}" for col in range(len(headers))))
