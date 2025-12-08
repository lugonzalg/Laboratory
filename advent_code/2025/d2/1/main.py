"""

For this problem we have a range of rumbers A-B. We need to find the numbers from A to B (both included) that have 
a repeated pattern.

Repeated pattern is a smaller number that repeats n times (n > 2) within the bigger number and fills all the longitude, i.e

    123123, 23132313, 222, etc

        - 123123: here we have the 123 number repeated twice
        - 23132313: here we have the 2313 number repeated twice
        - 2222: here we have the number 3 repeated 4 times

The repeated pattern is always the smallest pattern possible.
Patterns cannot start with 0.


Howto

We need to create the context window and iterate over the number validating the 
window repeats.

The window max size is len/2
The window cannot start with 0.
This is not a sliding window, it grows until len/2

"""
import argparse
from pathlib import Path

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

def main(filename: Path):
    
    ranges = filename.read_text().split(',')
    count = 0
    for num_range in ranges:
        A, B = num_range.split('-')
        print(f"range A: {A}")
        print(f"range B: {B}")
        for n in range(int(A), int(B)+1):
            # print(n)
            str_n = str(n)
            window = ""
            for c in str_n:
                window += c
                if len(window) > len(str_n) / 2:
                    break
                window_count = str_n.count(window)
                if window_count == 2 and window_count == len(str_n) / len(window):
                    print(f"pattern: {window}")
                    print(f"string: {str_n}")
                    count += n
                    break
        print(count)

if __name__ == "__main__":
    args = get_args()

    filename = args.filename
    main(filename)
