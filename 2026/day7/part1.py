from pathlib import Path
from collections import defaultdict

G = defaultdict(set)
instuctions = defaultdict(list)
cords = defaultdict(list[int])
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().strip()
    for line in lines.split("\n"):
        splited = line.split(" ")
        fr = splited[0]
        for i, word in enumerate(splited):
            if word == "at":
                x, y = splited[i + 1].split(",")
                cords[fr] = [int(x), int(y)]
            elif word == "from":
                G[fr].add(splited[i + 1])
                instuctions[fr].append(["from", splited[i - 1], splited[i + 1]])
            elif word == "and":
                G[fr].add(splited[i + 1])
                G[fr].add(splited[i - 1])
                instuctions[fr].append(["between", splited[i - 1], splited[i + 1]])

def get_cords(point):
    # get nessecery
    for needed_point in G[point]:
        # G[point].discard(needed_point)
        get_cords(needed_point)
    
    if len(cords[point]) != 0:
        return
    
    for instuction in instuctions[point]:
        inst = instuction[0]
        if inst == "from":
            dx, dy = instuction[1].split(",")
            dx = int(dx)
            dy = int(dy)
            x, y = cords[instuction[2]]
            cords[point] = [x + dx, y + dy]
        elif inst == "between":
            x1, y1 = cords[instuction[1]]
            x2, y2 = cords[instuction[2]]
            x = (x1 + x2) // 2
            y = (y1 + y2) // 2
            cords[point] = [x, y]

get_cords("SHOVEL")
print(cords["SHOVEL"])