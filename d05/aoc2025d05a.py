import sys


def parse_input() -> tuple[list[tuple[int, int]], list[int]]:
    fresh_ranges = []
    ingredients = []
    for line in sys.stdin:
        if not (line := line.strip()):
            continue
        if "-" in line:
            fresh_ranges.append(tuple(map(int, line.split("-"))))
        else:
            ingredients.append(int(line))
    return fresh_ranges, ingredients


def main():
    fresh_ranges, ingredients = parse_input()

    def is_fresh(ingredient: int) -> bool:
        for low, high in fresh_ranges:
            if low <= ingredient <= high:
                return True
        return False

    total = sum(is_fresh(ing) for ing in ingredients)
    print(total)


if __name__ == "__main__":
    main()
