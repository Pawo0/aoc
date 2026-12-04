from pathlib import Path

colors = ["r","o","y","g","b","v"]
colors_dict = { x:(i+1) for i, x in enumerate(colors)}


with open(Path(__file__).parent / "input.txt") as f:
    path = f.read().strip()

    last = colors[0]
    cnt = 0
    for step in path:
        if colors_dict[step] > colors_dict[last]:
            cnt += colors_dict[step] - colors_dict[last]
        else:
            cnt += len(colors) - (colors_dict[last] - colors_dict[step])
        last = step

    print(cnt)
