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
    print("▶ Ranks (rank = round in which the vertex was removed)\n")
    for rank, vertices in enumerate(rounds):
        for vertex in vertices:
            ranks[vertex] = rank
        print(f"Rank {rank}: {' '.join(str(v) for v in vertices)}")
    return ranks


def earliest_dates(matrix, ranks):
    """Compute earliest start dates for a valid graph in increasing rank order."""
    earliest = {0: 0}
    print("▶ Earliest dates (E = largest of E(pred) + duration of pred)\n")
    print("E(0) = 0")

    for vertex in sorted(ranks, key=ranks.__getitem__):
        if vertex == 0:
            continue

        preds = predecessors(matrix, vertex)
        earliest[vertex] = max(
            earliest[pred] + matrix[pred][vertex]
            for pred in preds
        )
        terms = [f"E({pred})+{matrix[pred][vertex]}" for pred in preds]
        values = [str(earliest[pred] + matrix[pred][vertex]) for pred in preds]
        if len(preds) == 1:
            print(f"E({vertex}) = {terms[0]} = {earliest[vertex]}")
        else:
            print(f"E({vertex}) = max({', '.join(terms)}) = max({', '.join(values)}) = {earliest[vertex]}")

    return earliest


def latest_dates(matrix, ranks, earliest):
    """Compute latest start dates for a valid graph in decreasing rank order."""
    end = len(matrix) - 1
    latest = {end: earliest[end]}
    print("\n▶ Latest dates (L = smallest of L(succ) - duration of the task)\n")
    print(f"L({end}) = E({end}) = {latest[end]}")

    for vertex in sorted(ranks, key=ranks.__getitem__, reverse=True):
        if vertex == end:
            continue

        succs = successors(matrix, vertex)
        latest[vertex] = min(
            latest[succ] - matrix[vertex][succ]
            for succ in succs
        )
        terms = [f"L({succ})-{matrix[vertex][succ]}" for succ in succs]
        values = [str(latest[succ] - matrix[vertex][succ]) for succ in succs]
        if len(succs) == 1:
            print(f"L({vertex}) = {terms[0]} = {latest[vertex]}")
        else:
            print(f"L({vertex}) = min({', '.join(terms)}) = min({', '.join(values)}) = {latest[vertex]}")

    return latest


def compute_floats(earliest, latest):
    """Compute the total float of each vertex as latest minus earliest."""
    floats = {}
    print("\n▶ Total floats (float = L - E)\n")

    for vertex in sorted(earliest):
        floats[vertex] = latest[vertex] - earliest[vertex]
        print(f"Float({vertex}) = {latest[vertex]} - {earliest[vertex]} = {floats[vertex]}")

    return floats