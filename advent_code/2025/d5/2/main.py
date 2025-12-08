"""
I will receive as input a list of ranges and a list of ids. For each ID I need to iterate over them
and check if matches a range, if so ++

read
create ranges list
create ids list
iterate ids
check range

BONUS1:

    We need to return the number of unique ids that are fresh. As before we are given
    an array of ranges, insert the indeces to a set and return the length of the set.

BONUS2:
    iterating over all range entries is unfeasable. First I need to read all ranges and sort
    them by start.

    After sorting ranges we need to merge the overlapping ones

"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    text = filename.read_text().split()
    ranges = []
    ids = []

    for line in text:

        if '-' in line:
            ranges.append(list(map(int, line.split('-'))))
        else:
            ids.append(int(line))

    ranges = sorted(ranges, key=lambda x: x[0])

    print("-----------")
    n = len(ranges)
    idx = 0
    changed = 1
    while changed:
        changed = 0
        n = len(ranges)
        idx = 0
        print(ranges)
        while idx < n - 1:
            if ranges[idx][1] >= ranges[idx+1][0]:
                ranges[idx][1] = max(ranges[idx+1][1], ranges[idx][1])
                ranges.pop(idx+1)
                n = n - 1
                changed = 1
            idx = idx + 1
        print(ranges)

    total = 0
    for entry in ranges:
        total = total + 1 + entry[1] - entry[0]

    print(ranges)
    print(f"total: {total}")

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
