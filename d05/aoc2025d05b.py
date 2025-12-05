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


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ranges.sort()
    merged = ranges[:1]
    for a, b in ranges[1:]:
        last_a, last_b = merged[-1]
        if last_b + 1 >= a:
            merged[-1] = (last_a, max(last_b, b))
        else:
            merged.append((a, b))
    return merged


def main():
    fresh_ranges, _ = parse_input()
    merged = merge_ranges(fresh_ranges)
    total = sum(b - a + 1 for a, b in merged)
    print(total)


if __name__ == "__main__":
    main()
