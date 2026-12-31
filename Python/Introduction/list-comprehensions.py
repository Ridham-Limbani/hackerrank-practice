# https://www.hackerrank.com/challenges/list-comprehensions/problem
# HackerRank: List Comprehensions
#
# Print all coordinates in the cuboid from (0, 0, 0) to (x, y, z),
# excluding coordinates whose values sum to n.

x = int(input())
y = int(input())
z = int(input())
n = int(input())

coordinates = [
    [i, j, k]
    for i in range(x + 1)
    for j in range(y + 1)
    for k in range(z + 1)
    if i + j + k != n
]

print(coordinates)



#using normal for loop.

x=1
y=1
z=1
n=2
result=[]

for i in range(x+1):
    for j in range(y+1):
        for k in range(z+1):
            if i+j+k!=n:
                result.append([i,j,k])
print(result)


"""
================================================================================
PYTHON COMPREHENSIONS — COMPLETE REVISION NOTES & CODE
================================================================================

1. HOW PYTHON ACTUALLY EXECUTES A COMPREHENSION
   [expr for A in outer for B in inner if cond]
   is a mechanical rewrite of stacked loops building a temporary list:

       _temp = []
       for A in outer:          # 1. Evaluated first (outermost, slowest)
           for B in inner:      # 2. Re-evaluated per A (inner, fastest)
               if cond:         # 3. Guard checked per (A, B)
                   _temp.append(expr)

2. INCLUSIVE BOUNDS (`range`)
   `range(x + 1)` gives 0, 1, ..., x because `range(stop)` stops before `stop`.

3. `if` (FILTER) vs `if/else` (TERNARY VALUE SELECTOR)
   - Filter (drops items, changes length):
       [x for x in nums if x % 2 == 0]
   - Value choice (keeps every item, same length):
       ["even" if x % 2 == 0 else "odd" for x in nums]

4. FLATTENING TRAP (`cell` vs `row`)
   - Flatten 2D -> 1D:
       [cell for row in matrix for cell in row]
   - Trap:
       [row for row in matrix for cell in row if cell > 0]
       Appends the WHOLE `row` reference once per matching `cell` (duplicates
       rows if multiple cells in that row match; does NOT filter inside rows).

5. TRANSPOSING A 2D MATRIX (2x3 -> 3x2)
   - Outer loop = new rows (old columns), inner loop = old rows.
   - Shortcut for rectangular matrices: [list(col) for col in zip(*matrix)]

6. SCOPE & `NameError` TRAP
   - Inner iterables MAY reference outer variables:
       for row in grid for cell in row
   - Leading/earlier iterables CANNOT reference later loop variables:
       [x for x in row for row in grid]  -> NameError

7. UNSORTED INPUTS & THE LEXICOGRAPHIC MYTH
   - Comprehensions do NOT auto-sort; they preserve iteration order.
   - HackerRank 3D output looks lexicographic only because range(0, k+1) is asc.
   - If nums = [4, 1, 2], first element of [(a, b) for a in nums for b in nums]
     is (4, 4), NOT (4, 1).
   - If outer = [2, 1], [[i, j] for i in [2, 1] for j in [0, 1]] starts with
     [2, 0], [2, 1], [1, 0], [1, 1] (not lexicographically sorted).

8. SET & DICT COMPREHENSIONS
   - Set (unique values, no `:` in leading expr):
       {cell % 2 for row in matrix for cell in row}
   - Dict (uses `key: value`):
       {(r, c): matrix[r][c] for r in rows for c in cols}
   - Key collision rule: later iterations OVERWRITE earlier values (last wins).
================================================================================
"""


def solve_3d_coordinates(x: int, y: int, z: int, n: int) -> list[list[int]]:
    """HackerRank 3D grid coordinates excluding sum == n."""
    return [
        [i, j, k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if i + j + k != n
    ]


def flatten_matrix(matrix: list[list[int]]) -> list[int]:
    """2D -> 1D (use `cell`, NOT `row`)."""
    return [cell for row in matrix for cell in row]


def flatten_evens(matrix: list[list[int]]) -> list[int]:
    """2D -> 1D filtered to even numbers."""
    return [cell for row in matrix for cell in row if cell % 2 == 0]


def transpose_matrix(matrix: list[list[int]]) -> list[list[int]]:
    """2D (r x c) -> 2D (c x r)."""
    if not matrix:
        return []
    num_rows = len(matrix)
    num_cols = len(matrix[0])
    return [
        [matrix[r][c] for r in range(num_rows)]
        for c in range(num_cols)
    ]


def run_revision_checks() -> None:
    # 1. HackerRank example (x=1, y=1, z=1, n=2)
    coords = solve_3d_coordinates(1, 1, 1, 2)
    assert coords == [
        [0, 0, 0],
        [0, 0, 1],
        [0, 1, 0],
        [1, 0, 0],
        [1, 1, 1],
    ]

    # 2. Flattening & filtering
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    assert flatten_matrix(matrix) == [1, 2, 3, 4, 5, 6]
    assert flatten_evens(matrix) == [2, 4, 6]

    # Trap demo: keeping `row` instead of `cell` on [[1, -2], [3, 4]]
    trap_matrix = [[1, -2], [3, 4]]
    trap_out = [row for row in trap_matrix for cell in row if cell > 0]
    assert trap_out == [[1, -2], [3, 4], [3, 4]]

    # 3. Transposing (2x3 -> 3x2)
    assert transpose_matrix(matrix) == [[1, 4], [2, 5], [3, 6]]

    # 4. Ternary if/else (same length) vs filter if (shorter)
    nums = [4, 1, 2]
    labels = ["even" if x % 2 == 0 else "odd" for x in nums]
    assert labels == ["even", "odd", "even"]

    # 5. Unsorted input & order preservation
    pairs = [(a, b) for a in nums for b in nums]
    assert pairs[0] == (4, 4)

    non_lex = [[i, j] for i in [2, 1] for j in [0, 1]]
    assert non_lex == [[2, 0], [2, 1], [1, 0], [1, 1]]

    # 6. Set comprehension (deduped)
    grid = [[2, 4, 2], [6, 4, 8]]
    unique_vals = {cell for row in grid for cell in row}
    assert unique_vals == {2, 4, 6, 8}

    # 7. Dict comprehension (coord map + key collision overwrite)
    coord_map = {(r, c): matrix[r][c] for r in range(2) for c in range(3)}
    assert coord_map[(1, 2)] == 6

    small = [[1, 2], [3, 4]]
    collisions = {cell % 2: cell for row in small for cell in row}
    assert collisions == {0: 4, 1: 3}

    print("All comprehension revision checks passed.")


if __name__ == "__main__":
    run_revision_checks()