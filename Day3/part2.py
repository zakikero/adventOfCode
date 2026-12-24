from itertools import combinations
from pathlib import Path


def count_squares(grid: list[str]) -> int:
    trees = {
        (x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == "#"
    }
    count = 0
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx, dy = x2 - x1, y2 - y1
        sx, sy = x1 + x2, y1 + y2
        if (sx - dy) % 2 or (sy + dx) % 2:
            continue
        p3 = ((sx - dy) // 2, (sy + dx) // 2)
        p4 = ((sx + dy) // 2, (sy - dx) // 2)
        if p3 in trees and p4 in trees:
            count += 1
    return count // 2


if __name__ == "__main__":
    grid = Path(__file__).with_name("input.txt").read_text().splitlines()
    print(count_squares(grid))
