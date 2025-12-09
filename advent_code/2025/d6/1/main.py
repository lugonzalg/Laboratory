"""
"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    text = filename.read_text().split("\n")
    nums = []
    ops = []
    for line in text:
        elems = line.split()
        new_nums = []
        for elem in elems:
            if elem.isdigit():
                new_nums.append(elem)
            else:
                ops.append(elem)
        if new_nums:
            nums.append(new_nums)

    print(len(nums[0]))
    print(len(ops))
    total = 0
    for x in range(len(ops)):
        ops_total = 0
        for y in range(len(nums)):
            match ops[x]:

                case '+':
                    ops_total = ops_total + int(nums[y][x])
                case '*':
                    if ops_total == 0:
                        ops_total = 1
                    ops_total = ops_total * int(nums[y][x])
                case _:
                    raise RuntimeError("non implemented operation")

        total = total + ops_total
        print(ops_total)
    print(total)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
