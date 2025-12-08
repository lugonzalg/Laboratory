"""
I will receive as input a list of ranges and a list of ids. For each ID I need to iterate over them
and check if matches a range, if so ++

read
create ranges list
create ids list
iterate ids
check range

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

    total = 0
    for id in ids:
        for range in ranges:
            if range[0] <= id and id <= range[1]:
                total = total + 1
                break

    print(total)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
