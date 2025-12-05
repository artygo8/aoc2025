from itertools import accumulate
import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def main():
    data = parse_input()

    total = 0

    def _special_add(a: int, b: int) -> int:
        nonlocal total
        while a + b > 100:
            total += 1
            b -= 100
        return (a + b) % 100

    def _special_sub(a: int, b: int) -> int:
        nonlocal total
        while a - b < 0:
            total += 1
            b -= 100
        if a == 0:
            total -= 1
        return a - b

    def _action(acc: int, val: str) -> int:
        direction, number = val[0], int(val[1:])
        operation = _special_add if direction == "R" else _special_sub
        value = operation(acc, number)
        return value

    solution_a = list(accumulate([50] + data, _action)).count(0)
    solution_b = total + solution_a
    print(solution_a, solution_b)


if __name__ == "__main__":
    main()
