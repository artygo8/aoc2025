from itertools import product
import sys


def parse_input() -> list[list[str]]:
    return [list(l) for line in sys.stdin if (l := line.strip())]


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

    total = 0
    while 1:
        did_something = False
        for x, y in product(range(width), range(height)):
            if input_[y][x] == "@" and get_neighbors(x, y).count("@") <= 4:
                total += 1
                input_[y][x] = "O"
                did_something = True

        if not did_something:
            break

    print(total)


if __name__ == "__main__":
    main()
