"""

we are given a grid of '.-^S'
when we find a ^ we need to split the beam. when we find a . we go straight.

Idea1:

    while . loop down if ^ is find recursivelly call left right 

"""
import argparse
from pathlib import Path

total = 0

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def print_grid(grid):

    for row in grid:
        for c in row:
            print(c, end="")
        print()

def traverse_grid(y: int, y_lim: int, x: int, x_lim: int, grid: list[list[str]]):
    global total

    while y < y_lim and x < x_lim:
        # print_grid(grid)
        # print(f"total: {total}")
        if grid[y][x] == '|':
            break

        if grid[y][x] == '^':
            total = total + 1
            traverse_grid(y, y_lim, x-1, x_lim, grid)
            traverse_grid(y, y_lim, x+1, x_lim, grid)
            break
        grid[y][x] = '|'
        y = y + 1

def main(filename: Path):
    # print(filename)
    grid = filename.read_text().split()
    new_grid = []
    for row in grid:
        new_grid.append(list(row))
    grid = new_grid
    start_pos = grid[0].index('S')
    # print_grid(grid)
    traverse_grid(0, len(grid), start_pos, len(grid[0]), grid)
    # print()
    # print_grid(grid)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
    print(total)
