import sys
from collections import Counter
from math import prod

data = sys.stdin.read()


def preprocessing(data):
    data = data.split('\n')[:-1]
    return [int(x) for x in data]

def part1(data):
    m = Counter(preprocessing(data)).most_common(3)
    return prod([id for id, _ in m])


def part2(data):
    m = Counter(preprocessing(data)).most_common()[-3:]
    return prod([id for id, _ in m])


print(part1(data))
print(part2(data))
