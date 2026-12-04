from pathlib import Path

grid = []
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().strip()
    for line in lines.split("\n"):
        grid.append(list(line))



cnt = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == ".":
            continue
        for x in range(1, min(len(grid) - i, len(grid[0]) - j)):
            if grid[i][j + x] == "#" and grid[i + x][j] == "#" and grid[i + x][j + x] == "#":
                cnt += 1

print(cnt)