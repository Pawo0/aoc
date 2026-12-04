from collections import defaultdict, Counter


data = []
while x := input():
    data.append(x)

most_common = Counter(data)

# print(most_common)

most_common = most_common.most_common()[:len(most_common)-4:-1]

print(most_common)
res = 1
for x, _ in most_common:
    res *= int(x)

print(res)