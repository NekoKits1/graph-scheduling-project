# calendar_calc.py — Lea (issue #5) · checked by Mayer
# Ranks, earliest dates, latest dates and floats, each with its trace.
#
# Functions to write — shared names, do not rename them (README, section 4):
#   compute_ranks(matrix)                    -> ranks, or None if there is a cycle
#       (uses eliminate_entry_points from checks.py, without printing the rounds again)
#   earliest_dates(matrix, ranks)            -> earliest
#   latest_dates(matrix, ranks, earliest)    -> latest   (L(n+1) = E(n+1))
#   compute_floats(earliest, latest)         -> floats   (L - E)


from checks import eliminate_entry_points
from graph import predecessors, successors


def compute_ranks(matrix):
    """Assign each vertex its elimination round, or return None for a cycle."""
    rounds, remaining = eliminate_entry_points(matrix, show_trace=False)
    if remaining:
        return None

    ranks = {}
    print("\n* Ranks")
    for rank, vertices in enumerate(rounds):
        for vertex in vertices:
            ranks[vertex] = rank
            print(f"Rank({vertex}) = {rank}")
    return ranks


def earliest_dates(matrix, ranks):
    """Compute earliest start dates for a valid graph in increasing rank order."""
    earliest = {0: 0}
    print("\n* Earliest dates")
    print("E(0) = 0")

    for vertex in sorted(ranks, key=ranks.__getitem__):
        if vertex == 0:
            continue

        earliest[vertex] = max(
            earliest[pred] + matrix[pred][vertex]
            for pred in predecessors(matrix, vertex)
        )
        print(f"E({vertex}) = {earliest[vertex]}")

    return earliest


def latest_dates(matrix, ranks, earliest):
    """Compute latest start dates for a valid graph in decreasing rank order."""
    end = len(matrix) - 1
    latest = {end: earliest[end]}
    print("\n* Latest dates")
    print(f"L({end}) = E({end}) = {latest[end]}")

    for vertex in sorted(ranks, key=ranks.__getitem__, reverse=True):
        if vertex == end:
            continue

        latest[vertex] = min(
            latest[succ] - matrix[vertex][succ]
            for succ in successors(matrix, vertex)
        )
        print(f"L({vertex}) = {latest[vertex]}")

    return latest


def compute_floats(earliest, latest):
    """Compute the total float of each vertex as latest minus earliest."""
    floats = {}
    print("\n* Total floats")

    for vertex in sorted(earliest):
        floats[vertex] = latest[vertex] - earliest[vertex]
        print(f"Float({vertex}) = {latest[vertex]} - {earliest[vertex]} = {floats[vertex]}")

    return floats