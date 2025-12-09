"""

We receive as input a list of numbers and ops. The numbers represent the elems for the opertaion.
The ops represent the sign of the op.

This numbers are composed from top to bottom starting from the right, i.e:

    12xx
    1234

For this, we need first to fill the x gaps with 0s:

    1200
    1234

Now with all the spaces filled we need to merge the num
so we get the numbers for the operation:

    4 (sign) 3 (sign) 22 (sign) 11

Then we appliy the sign of the registred ops:

    4 + 3 + 22 + 11 = 40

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
    max_num_length = 0

    for line in text:
        for elem in line.split():
            if elem.isdigit():
                max_num_length = max(max_num_length, len(elem))
            else:
                ops.append(elem)

    for line in text:
        print(len(line))

    print(nums)
    

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
