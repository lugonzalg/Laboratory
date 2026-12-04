# input: list of ints
# problem: find top k occurrences and multiply them
# howto: 1- create method that returns topk in descendent order
#        2- multiply them


import sys
import common

ROUTE = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
M = len(ROUTE)

def main() -> int:
    text = common.parse_input(sys.argv[1])
    program = text[0].strip()

    i = 0
    j = 0
    n = len(program)
    result = 0

    while i < n:
        while True:
            if program[i] == ROUTE[j]:
                break
            result += 1
            j = (j + 1) % M

        i += 1
        if i < n and program[i] == ROUTE[j]:
            result += 1
            j = (j + 1) % M
    
    print(result)
    return 0

if __name__ == "__main__":
    main()
