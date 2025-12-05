import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def pick_max(line: str, count: int) -> str:
    biggest = max(line[: -count + 1] if count > 1 else line)
    pos_biggest = line.index(biggest)
    line = line[pos_biggest + 1 :]
    if count > 1:
        return biggest + pick_max(line, count - 1)
    return biggest


def main():
    solution = sum(int(pick_max(line, 12)) for line in parse_input())
    print(solution)


if __name__ == "__main__":
    main()
