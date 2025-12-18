from collections.abc import Iterator
from functools import reduce
from itertools import accumulate
from pathlib import Path
from typing import Final

INPUT: Final[Path] = Path(__file__).parent.parent / "data" / "day1.txt"


def parse_line(line: str) -> int:
    """Parse a single line into a signed integer."""
    direction, value = line[0], int(line[1:])
    return -value if direction == "L" else value


def read_data(path: Path = INPUT) -> Iterator[int]:
    """Yield parsed integers from the input file."""
    return map(parse_line, path.read_text().splitlines())


def part1(data: Iterator[int], start: int = 50) -> int:
    """Count positions that land exactly on multiples of 100."""
    positions = accumulate(data, initial=start)
    return sum(1 for pos in positions if pos % 100 == 0)


def count_crossings(state: tuple[int, int], current: int) -> tuple[int, int]:
    """Count 100-boundary crossings between previous and current position."""
    count, prev = state
    if current >= prev:
        crossings = current // 100 - prev // 100
    else:
        crossings = (prev - 1) // 100 - (current - 1) // 100
    return (count + crossings, current)


def part2(data: Iterator[int], start: int = 50) -> int:
    """Count total 100-boundary crossings."""
    positions = accumulate(data, initial=start)
    final_count, _ = reduce(count_crossings, positions, (0, start))
    return final_count


if __name__ == "__main__":
    print(f"Part 1: {part1(read_data())}")
    print(f"Part 2: {part2(read_data())}")
