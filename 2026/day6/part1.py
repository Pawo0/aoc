from math import sqrt
from pathlib import Path
from collections import defaultdict

G = defaultdict(set)
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().strip()
    for line in lines.split("\n"):
        fr, res = line.split("-")
        to = res.split(",")
        G[fr].update(set(to))
        for el in to:
            G[el].add(fr)

while len(G) > 1:
    extreme_points = []
    for key, val in G.items():
        if len(val) != 4:
            extreme_points.append(key)
    for point in extreme_points:
        G.pop(point, None)

    for key, val in G.items():
        for point in extreme_points:
            val.discard(point)

print(G.keys())