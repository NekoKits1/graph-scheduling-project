# Hand-calculated results — Mayer

## mayer_zero_float_trap.txt

4 real tasks, 6 vertices, 7 edges. Edges (start, end, weight):

```text
0 1 0
0 2 0
1 3 2
1 4 2
2 4 6
3 5 5
4 5 1
```

All other matrix cells are `None`.

```text
   0 1 2 3 4 5
0  * 0 0 * * *
1  * * * 2 2 *
2  * * * * 6 *
3  * * * * * 5
4  * * * * * 1
5  * * * * * *
```

- One entry: `0`. One exit: `5`.
- Elimination rounds: `[0]`, `[1, 2]`, `[3, 4]`, `[5]` → no cycle.
- Same outgoing weights: pass. Edges leaving 0 weigh 0: pass. No negative edge: pass.
- Valid scheduling graph.

| Vertex | Duration | Rank | E | L | Float |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 0 | 0 | 0 |
| 2 | 6 | 1 | 0 | 0 | 0 |
| 3 | 5 | 2 | 2 | 2 | 0 |
| 4 | 1 | 2 | 6 | 6 | 0 |
| 5 | 0 | 3 | 7 | 7 | 0 |

Forward pass: E(1) = E(2) = 0; E(3) = 0 + 2 = 2; E(4) = max(0 + 2, 0 + 6) = 6; E(5) = max(2 + 5, 6 + 1) = 7.

Backward pass: L(5) = 7; L(3) = 7 - 5 = 2; L(4) = 7 - 1 = 6; L(1) = min(2 - 2, 6 - 2) = 0; L(2) = 6 - 6 = 0; L(0) = min(0, 0) = 0.

Every vertex has float `0`, yet edge `1 -> 4` is not tight (`E(1) + 2 = 2 != 6 = E(4)`), so `0 -> 1 -> 4 -> 5` (length 3) is NOT critical.

Project duration: `7`. Critical paths:
- 0 → 1 → 3 → 5
- 0 → 2 → 4 → 5

## mayer_multiple_critical.txt

7 real tasks, 9 vertices, 11 edges. Edges (start, end, weight):

```text
0 1 0
0 2 0
1 3 3
1 6 3
2 3 3
3 4 2
3 5 2
4 7 4
5 7 4
6 7 5
7 8 1
```

All other matrix cells are `None`.

- One entry: `0`. One exit: `8`.
- Elimination rounds: `[0]`, `[1, 2]`, `[3, 6]`, `[4, 5]`, `[7]`, `[8]` → no cycle.
- Same outgoing weights: pass. Edges leaving 0 weigh 0: pass. No negative edge: pass.
- Valid scheduling graph.

| Vertex | Duration | Rank | E | L | Float |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 3 | 1 | 0 | 0 | 0 |
| 2 | 3 | 1 | 0 | 0 | 0 |
| 3 | 2 | 2 | 3 | 3 | 0 |
| 4 | 4 | 3 | 5 | 5 | 0 |
| 5 | 4 | 3 | 5 | 5 | 0 |
| 6 | 5 | 2 | 3 | 4 | 1 |
| 7 | 1 | 4 | 9 | 9 | 0 |
| 8 | 0 | 5 | 10 | 10 | 0 |

Forward pass: E(1) = E(2) = 0; E(3) = max(0 + 3, 0 + 3) = 3; E(6) = 0 + 3 = 3; E(4) = 3 + 2 = 5; E(5) = 3 + 2 = 5; E(7) = max(5 + 4, 5 + 4, 3 + 5) = 9; E(8) = 9 + 1 = 10.

Backward pass: L(8) = 10; L(7) = 10 - 1 = 9; L(4) = 9 - 4 = 5; L(5) = 9 - 4 = 5; L(6) = 9 - 5 = 4; L(3) = min(5 - 2, 5 - 2) = 3; L(1) = min(3 - 3, 4 - 3) = 0; L(2) = 3 - 3 = 0; L(0) = min(0, 0) = 0.

Project duration: `10`. Critical paths (4 paths from two consecutive diamonds, excluding task 6 whose float is 1):
- 0 → 1 → 3 → 4 → 7 → 8
- 0 → 1 → 3 → 5 → 7 → 8
- 0 → 2 → 3 → 4 → 7 → 8
- 0 → 2 → 3 → 5 → 7 → 8
