import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def main():
    total = 0
    for line in parse_input():
        a = max(line[:-1])
        pos_a = line.index(a)
        b = max(line[pos_a + 1 :])
        total += int(a + b)
    print(total)


if __name__ == "__main__":
    main()
