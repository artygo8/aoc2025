import sys
from collections import defaultdict


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def main():
    data = parse_input()

    beam_position_counts = defaultdict(int)
    beam_position_counts[data.pop(0).index("S")] = 1
    for line in data:
        for beam in list(beam_position_counts.keys()):
            if line[beam] != "^":
                continue
            count = beam_position_counts.pop(beam)
            beam_position_counts[beam - 1] += count
            beam_position_counts[beam + 1] += count

    solution = sum(beam_position_counts.values())
    print(solution)


if __name__ == "__main__":
    main()
