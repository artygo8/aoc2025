from itertools import batched
import sys


def extended_range(start, end):
    return range(start, end + 1)


def _is_invalid(item: str) -> bool:
    for l in range(1, len(item) // 2 + 1):
        parts = batched(item, l)
        if len(set(parts)) == 1:
            return True
    return False


def parse_input() -> tuple[tuple, ...]:
    return [
        x
        for line in sys.stdin
        if (l := line.strip())
        for value in l.split(",")
        for x in extended_range(*map(int, value.split("-")))
        if _is_invalid(str(x))
    ]


def main():
    data = parse_input()
    solution = sum(data)
    print(solution)


if __name__ == "__main__":
    main()
