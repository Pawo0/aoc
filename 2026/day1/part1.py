from collections import defaultdict, Counter
from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read().split()

most_common = Counter(data).most_common(3)

res = 1
for x, _ in most_common:
    res *= int(x)

print(res)