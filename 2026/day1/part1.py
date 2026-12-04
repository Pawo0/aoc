from collections import defaultdict, Counter

data = []
while x := input():
    data.append(x)

most_common = Counter(data).most_common(3)

res = 1
for x, _ in most_common:
    res *= int(x)

print(res)