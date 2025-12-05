from itertools import product
import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def main():
    input_ = parse_input()
    width = len(input_[0])
    height = len(input_)

    def get_neighbors(x: int, y: int) -> list[str]:
        neighbors = []
        for dx, dy in product([-1, 0, 1], repeat=2):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                neighbors.append(input_[ny][nx])
        return neighbors

    total = sum(
        input_[y][x] == "@" and get_neighbors(x, y).count("@") <= 4
        for x, y in product(range(width), range(height))
    )
    print(total)


if __name__ == "__main__":
    main()
