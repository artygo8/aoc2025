from operator import add, sub
from itertools import accumulate
import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def _action(acc: int, val: str) -> int:
    direction, number = val[0], int(val[1:])
    operation = add if direction == "R" else sub
    return operation(acc, number) % 100


def main():
    data = parse_input()
    solution = list(accumulate([50] + data, _action)).count(0)
    print(solution)


if __name__ == "__main__":
    main()
