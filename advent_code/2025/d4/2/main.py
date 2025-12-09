"""

I need to look for kernels of 3x3 with less than 4 @.

I have a grid of NxM. I need to create one of N+1xM+1

The start position is x,y = 1,1 and we need to iterate until len(x) - 1

"""
import argparse
from pathlib import Path
from copy import deepcopy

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

def main(filename: Path):
    
    grid = filename.read_text().split()
    print(grid)
    for idx, line in enumerate(grid):
        line = list(f".{line}.")
        grid[idx] = line

    print(grid)
    new_line = list("."*len(grid[0]))
    grid.insert(0, new_line)
    grid.append(new_line)
    print(grid)

    y_len = len(grid)
    print(grid[0])
    print(grid[0][0])
    x_len = len(grid[0])
    print(f"y_len: {y_len}")
    print(f"x_len: {x_len}")
    total = 0
    score = 1
    while score:
        copy_grid = deepcopy(grid)
        score = 0
        for y in range(1, y_len - 1):
            count = 0
            for x in range(1, x_len - 1):
                if grid[y][x] == '@':
                    # print(grid[y-1][x-1:x+2])
                    # print(grid[y][x-1:x+2])
                    # print(grid[y+1][x-1:x+2])
                    count = grid[y-1][x-1:x+2].count('@')
                    count = count + grid[y][x-1:x+2].count('@')
                    count = count + grid[y+1][x-1:x+2].count('@')
                    if count <= 4:
                        score += 1
                        copy_grid[y][x] = '.'
                # print(count)
                # print_grid(grid)
                # print(grid[y][x], end="")
        grid = copy_grid
        total += score
        print()
    print(grid)
    print(total)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
