# You are given a 2D integer array grid of size m × n and an integer array
#  target of length 2, where target = [tr, tc] represents the target cell.
# Each cell (r, c) has four directions: Up, Down, Left, and Right.
# An open direction indicates a side of the cell through which movement is allowed,
#  while a closed direction prevents movement.
# These directions are defined by a 4-bit integer mask grid[r][c],
#  where a set bit indicates that the direction is open:
# bit_position | value | direction
# 0 - 1 - up
# 1 - 2 - right
# 2 - 4 - down
# 3 - 8 - left
# You can move from a cell to an adjacent cell through an open direction.
# For any two adjacent cells, their shared side is either open
#  in both cells or closed in both cells.
# You can enter the grid only through a boundary cell that has an open direction
#  pointing outside the grid.
# Entering the grid or moving between adjacent cells costs 1 step.
# Return the minimum number of steps required to reach cell target,
#  or -1 if it cannot be reached.
# --- --- --- ---
# 1 <= m == grid.length, n == grid[i].length <= 1000
# 1 <= m * n <= 10 ** 5
# 0 <= grid[r][c] <= 15
# target = [tr, tc]
# 0 <= tr < m
# 0 <= tc < n
# For any two adjacent cells, their shared side is either open in both cells or closed in both cells.
import heapq


def min_steps_to_target(grid: list[list[int]], target: list[int]) -> int:
    # working_solution: (18.00%, 38.32%) -> (1569ms, 38.3mb)  Time: O((m * n) * log (m * n)) Space: O(m * n)
    
    def get_available_directions(value: int) -> list[int]:
        directions: list[int] = [0 for _ in range(4)]
        # Setting them in place
        bin_value: str = bin(value)[2:]
        for index in range(-1, (len(bin_value) * -1) - 1, -1):
            directions[index] = 1 if '1' == bin_value[index] else 0

        return directions
    
    max_row: int = len(grid)
    max_col: int = len(grid[0])
    # index | direction
    # 0 - left
    # 1 - down
    # 2 - right
    # 3 - up
    # {dy, dx}
    options: dict[int, tuple[int, int]] = {
        0: (0, -1),
        1: (1, 0),
        2: (0, 1),
        3: (-1, 0),
    }
    starting_cells: list[tuple[int, int, int]] = []
    # Get all of the starting points border cells
    # First and last rows.
    last_row: int = max_row - 1
    last_col: int = max_col - 1
    for t_row in [0, last_row]:
        t_col: int = 0
        cur_value: int = grid[t_row][t_col]
        directions: list[int] = get_available_directions(cur_value)    
        # We good with: left, top
        if 0 == t_row and (1 == directions[0] or 1 == directions[3]):
                starting_cells.append(
                    (1, t_row, t_col)
                )
        # We good with: left, bottom
        elif last_row == t_row and (1 == directions[0] or 1 == directions[1]):
                starting_cells.append(
                    (1, t_row, t_col)
                )
        for col in range(1, last_col):
            cur_value = grid[t_row][col]
            directions = get_available_directions(cur_value)
            # We good with: top
            if 0 == t_row and 1 == directions[3]:
                starting_cells.append(
                    (1, t_row, col)
                )
            # We good with: bottom
            elif last_row == t_row and 1 == directions[1]:
                starting_cells.append(
                    (1, t_row, col)
                )
        cur_value = grid[t_row][last_col]
        directions = get_available_directions(cur_value)
        # We good with: top, right
        if 0 == t_row and (1 == directions[3] or 1 == directions[2]):
            starting_cells.append(
                (1, t_row, last_col)
            )
        # We good with: bottom, right
        elif last_row == t_row and (1 == directions[1] or 1 == directions[2]):
            starting_cells.append(
                (1, t_row, last_col)
            )
    # First and last columns.
    # > Corner cells are already checked
    for t_col in [0, last_col]:
        for row in range(1, last_row):
            cur_value = grid[row][t_col]
            directions = get_available_directions(cur_value)
            # We good with: left
            if 0 == t_col and directions[0]:
                starting_cells.append(
                    (1, row, t_col)
                )
            # We good with: right
            elif last_col == t_col and directions[2]:
                starting_cells.append(
                    (1, row, t_col)
                )
    # [ (path, row, col) ]
    heap: list[tuple[int, int , int]] = starting_cells
    heapq.heapify(heap)
    visited: set[tuple[int, int]] = {
        (cell[1], cell[2]) for cell in starting_cells
    }
    while heap:
        path, row, col = heapq.heappop(heap)
        if [row, col] == target:
            return path
        # [top, right, down, left]
        current_value: int = grid[row][col]
        directions: list[int] = get_available_directions(current_value)
        for index, direction in enumerate(directions):
            if 1 != direction:
                continue
            # (dy, dx)
            dy, dx = options[index]
            new_row: int = row + dy
            new_col: int = col + dx
            if (new_row, new_col) in visited:
                continue
            if not (0 <= new_row < max_row):
                continue
            if not (0 <= new_col < max_col):
                continue
            new_data: tuple[int, int, int] = (
                path + 1, new_row, new_col
            )
            heapq.heappush(heap, new_data)
            visited.add(
                (new_row, new_col)
            )

    return -1


# Time complexity: O((m * n) * log (m * n))
# m - length of the input array `grid`
# n - height of the input array `grid`
# --- --- --- ---
# Space complexity: O(m * n)


test_grid: list[list[int]] = [
    [3, 12, 0], [0, 3, 8]
]
test_target: list[int] = [1, 2]
test_out: int = 4
assert test_out == min_steps_to_target(test_grid, test_target)

test_grid = [
    [6, 12], [3, 9]
]
test_target = [1, 1]
test_out = -1
assert test_out == min_steps_to_target(test_grid, test_target)

test_grid = [[1]]
test_target = [0, 0]
test_out = 1
assert test_out == min_steps_to_target(test_grid, test_target)

test_grid = [
    [7, 15], [9, 3]
]
test_target = [0, 1]
test_out = 1
assert test_out == min_steps_to_target(test_grid, test_target)
