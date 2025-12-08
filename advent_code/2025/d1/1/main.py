"""

In this puzzel we have a lock. The lock can be openned by selecting the combination numbers.

To get the combination numbers we need to do a (L)eft and (R)ight movements. We have numbers from
1 to 99. A L1 movement is one step to left and R1 is one step to the right.

So we have LX and RX movements. The numbers are connected as a circle, you can go from 99 to 1 by RX
and from 1 to 99 by LX.

Idea 1:
    The first idea is to create an array and use circular index with %.

"""

from pathlib import Path
import argparse

def idea1(filename: Path):

    # Here we create the numbers
    # numbers = [num for num in range(1, 100)]
    # print(numbers)

    # we read the input
    instructions = filename.read_text().split()

    # Then with the instructions is just traverse it
    # and print out the obtained result
    # combination = []
    counter = 0
    idx = 50
    for inst in instructions:
        # print(inst)
        direction = inst[0]
        number = int(inst[1:])

        idx = (idx + (number if direction == 'R' else -number)) % 100
        # print(idx)
        if idx == 0:
            counter += 1
            # combination.append(str(idx))
    # print("".join(combination))
    print(counter)

def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=Path, required=True, help="file name")
    args = parser.parse_args()
    return args

if __name__ == "__main__":
    args = get_args()
    idea1(Path(args.filename))

"""
As I am using the idx to traverse an imaginary array of numbers there is no need in creating that array hehe
"""
