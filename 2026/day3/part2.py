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
        for x in range(1, max(len(grid), len(grid[0]))):
            for y in range(max(len(grid) , len(grid[0]) )):
                if x == 0 and y == 0:
                    continue
                # 1
                tmp_i = i + y
                tmp_j = j + x
                if tmp_i < 0 or tmp_j < 0 or tmp_i >= len(grid) or tmp_j >= len(grid[0]) or grid[tmp_i][tmp_j] != "#":
                    continue
                # 2
                tmp_i = tmp_i + x
                tmp_j = tmp_j - y
                if tmp_i < 0 or tmp_j < 0 or tmp_i >= len(grid) or tmp_j >= len(grid[0]) or grid[tmp_i][tmp_j] != "#":
                    continue
                # 3
                tmp_i = tmp_i - y
                tmp_j = tmp_j - x
                if tmp_i < 0 or tmp_j < 0 or tmp_i >= len(grid) or tmp_j >= len(grid[0]) or grid[tmp_i][tmp_j] != "#":
                    continue
                cnt += 1

            
print(cnt)