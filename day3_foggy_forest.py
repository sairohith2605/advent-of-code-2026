from math import sqrt

with open("inputs/day3.txt", "r", encoding="utf-8") as file:
    map = "".join([map_line.strip() for map_line in file])

HASH = "#"
grid = list(map)
grid_size = int(sqrt(len(grid)))

# ['#', '.', '.', '#', '.', '#', '#', '.', '.', '#', '#', '.', '#', '.', '.', '#']


def get_squares_from_point(pivot_idx: int = 0):
    squares_ctx = 0
    for i in range(grid_size):
        if all(
            x == HASH
            for x in [
                grid[pivot_idx],
                grid[pivot_idx + (grid_size - 1)],
                grid[pivot_idx + grid_size * (grid_size - 1)],
                grid[pivot_idx + grid_size * grid_size - 1],
            ]
        ):
            squares_ctx += 1
    return squares_ctx


# Go until n * (n-1) - 2
def compute_squares():
    sum_squares = 0
    for i in range(grid_size * (grid_size - 1) - 1):
        sum_squares += get_squares_from_point(i)


print(get_squares_from_point(0))
