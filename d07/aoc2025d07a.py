import sys


def parse_input() -> tuple[tuple, ...]:
    return [l for line in sys.stdin if (l := line.strip())]


def main():
    data = parse_input()
    tachyon_beams = {data.pop(0).index("S")}
    total = 0
    for line in data:
        for beam in list(tachyon_beams):
            if line[beam] != "^":
                continue
            total += 1
            tachyon_beams |= {beam - 1, beam + 1}
            tachyon_beams.remove(beam)

    print(total)


if __name__ == "__main__":
    main()
