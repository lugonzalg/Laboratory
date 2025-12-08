"""

For this problem we need to find biggest number of 2 digits in a string.
The window is a sliding window that increases.

IDEA1:

    create a sliding window that goes from i to j. We increment j and store max(result, int(i+j))

BONUS:

    Now the sliding window will contain a number of 12 digits. We need to iterate the number_string
    and using a util. This util receives as parameter a substr and returns the max_value and index.

"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def max_num(num_str: str) -> tuple[str, int]:

    print(f"num_str: {num_str}")
    max_digit = max(num_str)
    idx = num_str.index(max_digit)
    print(f"max_digit: {max_digit}")
    print(f"idx: {idx}")
    return max_digit, idx

def main(filename: Path):
    print(filename)

    lines = filename.read_text().split()
    total = 0
    for line in lines:
        print(line)
        n = len(line)
        res = []
        digits = 11
        idx = 0
        while digits >= 0 and idx < n-digits:
            num, num_idx = max_num(line[idx:n-digits])
            res.append(num)
            idx=idx+num_idx+1
            digits = digits - 1
        total = total + int("".join(res))
    print(total)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
