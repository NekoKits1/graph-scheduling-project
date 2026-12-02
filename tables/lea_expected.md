# Hand-calculated results — Lea

## table_05_two_bounds.txt

Five tasks give seven vertices and eight edges. The edges below specify the
value matrix as (row, column, weight). All other cells are `None`.

```text
0 1 0
0 4 0
1 2 2
1 3 2
2 5 3
3 5 1
4 2 4
5 6 2
```

The unique entry is 0 and the unique exit is 6. Elimination rounds are
{0}, {1, 4}, {2, 3}, {5}, {6}. The graph passes all six checks.

| Vertex | Duration | Rank | E | L | Total float |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 0 | 2 | 2 |
| 2 | 3 | 2 | 4 | 4 | 0 |
| 3 | 1 | 2 | 2 | 6 | 4 |
| 4 | 4 | 1 | 0 | 0 | 0 |
| 5 | 2 | 3 | 7 | 7 | 0 |
| 6 | 0 | 4 | 9 | 9 | 0 |

Forward pass: E(1) = E(4) = 0. E(2) = max(0 + 2, 0 + 4) = 4 and
E(3) = 0 + 2 = 2. E(5) = max(4 + 3, 2 + 1) = 7. E(6) = 7 + 2 = 9.

Backward pass: L(6) = 9 and L(5) = 9 − 2 = 7. L(2) = 7 − 3 = 4 and
L(3) = 7 − 1 = 6. L(1) = min(4 − 2, 6 − 2) = 2 and L(4) = 4 − 4 = 0.
L(0) = min(2, 0) = 0.

The critical path is 0 → 4 → 2 → 5 → 6. Its length is 9.

## table_06_zero_duration.txt

Six tasks give eight vertices and nine edges. All unlisted matrix cells
are `None`. Edge 3 → 4 has weight 0 because task 3 takes zero time.

```text
0 1 0
0 2 0
1 5 5
1 6 5
2 3 2
3 4 0
4 5 1
5 7 3
6 7 2
```

The unique entry is 0 and the unique exit is 7. Elimination rounds are
{0}, {1, 2}, {3, 6}, {4}, {5}, {7}. The graph passes all six checks.

| Vertex | Duration | Rank | E | L | Total float |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 5 | 1 | 0 | 0 | 0 |
| 2 | 2 | 1 | 0 | 2 | 2 |
| 3 | 0 | 2 | 2 | 4 | 2 |
| 4 | 1 | 3 | 2 | 4 | 2 |
| 5 | 3 | 4 | 5 | 5 | 0 |
| 6 | 2 | 2 | 5 | 6 | 1 |
| 7 | 0 | 5 | 8 | 8 | 0 |

Forward pass: E(1) = E(2) = 0. E(3) = 0 + 2 = 2, E(6) = 0 + 5 = 5 and
E(4) = 2 + 0 = 2. E(5) = max(0 + 5, 2 + 1) = 5, with the lower-ranked
predecessor 1 supplying the maximum. E(7) = max(5 + 3, 5 + 2) = 8.

Backward pass: L(7) = 8. L(5) = 8 − 3 = 5 and L(6) = 8 − 2 = 6.
L(4) = 5 − 1 = 4, L(3) = 4 − 0 = 4 and L(2) = 4 − 2 = 2.
L(1) = min(5 − 5, 6 − 5) = 0. L(0) = min(0, 2) = 0.

The critical path is 0 → 1 → 5 → 7. Its length is 8.
