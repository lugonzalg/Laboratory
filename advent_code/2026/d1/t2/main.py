# input: list of ints
# problem: find top k occurrences and multiply them
# howto: 1- create method that returns topk in descendent order
#        2- multiply them


import sys
import common
from collections import Counter

def main() -> int:
    text = common.parse_input(sys.argv[1])
    counter = Counter(map(int, text))
    
    print(counter)
    topk3 = list(counter.most_common())[-3:]
    print(topk3)
    result = 1

    for elem in topk3:
        result *= elem[0]
    print(result)

    return 0

if __name__ == "__main__":
    main()
