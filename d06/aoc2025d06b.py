from itertools import accumulate
from operator import add, mul
import sys


def parse_input() -> tuple[tuple, ...]:
    """
    returns [['4', '431', '623+'], ['175', '581', '32*'], ['8', '248', '369+'], ['356', '24', '1*']]
    """
    return [
        c.strip("|").split("|")
        for c in "|".join(
            [
                "".join(column).strip()
                for column in zip(*(list(line) for line in sys.stdin))
            ][::-1]
        ).split("||")
    ]


def main():
    data = parse_input()
    for row in data:
        *numbers, operator = row[-1]
        row[-1] = "".join(numbers)
        row.append(operator)

    total = sum(
        list(accumulate(map(int, numbers), {"+": add, "*": mul}[operator]))[-1]
        for *numbers, operator in data
    )
    print(total)


if __name__ == "__main__":
    main()
