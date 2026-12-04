from collections import defaultdict, Counter
from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read().split()

most_common = Counter(data)

# print(most_common)

most_common = most_common.most_common()[:len(most_common)-4:-1]

print(most_common)
res = 1
for x, _ in most_common:
    res *= int(x)

print(res)