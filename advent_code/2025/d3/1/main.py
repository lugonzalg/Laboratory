"""

For this problem we need to find biggest number of 2 digits in a string.
The window is a sliding window that increases.

IDEA1:

    create a sliding window that goes from i to j. We increment j and store max(result, int(i+j))

"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    print(filename)

    lines = filename.read_text().split()
    total = 0
    for line in lines:
        print(line)
        n = len(line)
        res = 0
        for i in range(n - 1):
            for j in range(i + 1, n):
                res = max(res, int(line[i] + line[j]))
        print(res)
        total += res
    print(total)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
