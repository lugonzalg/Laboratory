# input: list of ints
# problem:
#       There is a program string composed of r, o, y, g, b and v targets.
#       There is a route "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv", compose by targets.
#       
#       The program[i] is the next target step
#       We need to count the total steps
#       We need to get the longest trip re-arranging the program

# idea:
#       I need a data structure to store the possible steps I can do by target type, e.g:
#       r: 5
#       o: 0
#       ...
#       
#       With this when scoring the furtherst step I only consider the steps available
#
#       available_steps = {'r': count} AKA counter into dict
#       
#       When starting the journey. I have to check the furtherst target.
#       Make the journey and discount it. (if 0 pop)

# howto: 
#        1. Create a counter with the program
#        2. Get a dict from the counter
#        3. First loop until program exists
#        4. Second loop furtherst candidate, find, add, discount, if 0 remove


import sys
import time
import common
from collections import Counter

ROUTE = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
M = len(ROUTE)

def main() -> int:
    text = common.parse_input(sys.argv[1])
    program = text[0].strip()
    j = 0
    result = 0

    program_counter = Counter(program)
    # first loop
    while bool(program_counter):

        # second loop
        made_steps = []
        start = j
        for target in program_counter:
            steps = 0
            while target != ROUTE[j] or not steps:
                j = (j + 1) % M
                steps += 1
            made_steps.append((steps, target))
            j = start

        furthest = max(made_steps)
        furthest_target = furthest[1]
        print(f"furthest step: {furthest_target}")
        print(f"scores: {made_steps}")
        furthest_score = furthest[0]
        if furthest_score == 0:
            print("PANIC")
        result += furthest_score
        j = (j + furthest_score) % M

        program_counter[furthest_target] -= 1
        if program_counter[furthest_target] == 0:
            del program_counter[furthest_target]
    
    print(result)
    return 0

if __name__ == "__main__":
    main()
