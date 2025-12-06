from itertools import accumulate
from operator import add, mul
import sys


def parse_input() -> tuple[tuple, ...]:
    return tuple(zip(*(l.split() for line in sys.stdin if (l := line.strip()))))


def main():
    data = parse_input()
    print(data)
    total = sum(
        list(accumulate(map(int, numbers), {"+": add, "*": mul}[operator]))[-1]
        for *numbers, operator in data
    )
    print(total)


if __name__ == "__main__":
    main()
