"""

I need to find the maximum area of two points. I have all the points and I will apply this:

    area = (|ax - bx| + 1) * (|ay - by| + 1)

    just get the max.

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
    points = []
    for elem in filename.read_text().split():
        points.append(list(map(int, elem.split(','))))

    res = 0
    y = 0
    n = len(points)
    while y < n:
        x = 0
        while x < n:
            d1 = abs(points[y][0] - points[x][0]) + 1
            d2 = abs(points[y][1] - points[x][1]) + 1
            res = max(d1*d2, res)
            x = x + 1
        y = y + 1
    print(res)
    print(points)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
