import sys


def extended_range(start, end):
    return range(start, end + 1)


def _is_invalid(item: str) -> bool:
    parts = item[: len(item) // 2], item[len(item) // 2 :]
    return len(set(parts)) == 1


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
