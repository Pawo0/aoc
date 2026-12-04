from collections import defaultdict, Counter
from pathlib import Path

colors = ["r","o","y","g","b","v"]
colors_len = len(colors)
colors_dict = { x:(i+1) for i, x in enumerate(colors)}


def count_jump(last, step):
    if colors_dict[step] > colors_dict[last]:
        return colors_dict[step] - colors_dict[last]
    else:
        return len(colors) - (colors_dict[last] - colors_dict[step])


with open(Path(__file__).parent / "input.txt") as f:
    path = f.read().strip()

rest = len(path)
waypoints = Counter(path)

cnt = 0
last = colors[0]

while rest > 0:
    step = ''
    for i in range(colors_len):
        if waypoints[colors[(colors_dict[last] - 1  - i) % colors_len ] ] > 0:
            step = colors[colors_dict[last] - 1 - i]
            break

    waypoints[step] -= 1
    cnt += count_jump(last, step)
    rest -= 1
    last = step


print(cnt)