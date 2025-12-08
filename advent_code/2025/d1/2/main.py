"""

In this puzzel we have a lock. The lock can be openned by selecting the combination numbers.

To get the combination numbers we need to do a (L)eft and (R)ight movements. We have numbers from
1 to 99. A L1 movement is one step to left and R1 is one step to the right.

So we have LX and RX movements. The numbers are connected as a circle, you can go from 99 to 1 by RX
and from 1 to 99 by LX.

Idea 1:
    The first idea is to create an array and use circular index with %.

Bonus: 
    We need to count the number of times that we traverse 0.
    When we are at 0 is simple to notice the traverse. if 0 naisu
    Then if 0 have been traversed can be known as:

    nvm. n / 100 here we have the number of times that mathematically
    0 will be traversed and we just need to add the remainder

    nvm2. I just need to do the calculus of:
        
        0_traversed_times = |(idx + dir * moves) // 100|
        
        with this we know the hundreds, that means the times 0 is traversed.
        with the remainder we can add 1 if stays at 0 after the movements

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
        print(f"inst: {inst}")
        print(f"idx: {idx}")
        direction = inst[0]
        number = int(inst[1:])

        travels = number // 100
        number = number % 100
        print(f"travels: {travels}")
        counter += abs(travels)

        if direction == 'L' and idx and idx - number < 0:
            print(f"idx[{idx}] - number[{number}] = {idx - number}")
            counter += 1
        if direction == 'R' and idx + number > 100:
            print(f"idx[{idx}] + number[{number}] = {idx + number}")
            counter += 1

        idx = (idx + (number if direction == 'R' else -number)) % 100
        print(f"idx after moves: {idx}")
        if idx == 0:
            counter += 1
            # combination.append(str(idx))
        print(counter)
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
