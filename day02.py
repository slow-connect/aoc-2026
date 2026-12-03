from random import sample
import sys
from collections import Counter

data = sys.stdin.read()[:-1]
# data = "rybryb"s

def part1(data):
    sequence = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    pos = 'r'
    cnt = 0
    for c in data:
        s = sequence[c] - sequence[pos]
        cnt += s
        if s <= 0:
           cnt += 6
        pos = c
    return cnt

def get_max_distance(pos, available_chars):
    d, char = 0, '_'
    sequence = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    for c in available_chars:
        s = sequence[c] - sequence[pos]
        if s <= 0:
            s += 6
        if s >= d:
            d = s
            char = c
    return char, d


def part2(data):
    str = 'r'
    program_lenght = len(data)
    pos = 'r'
    cnt = 0
    data = dict(Counter(data))
    for _ in range(program_lenght):
        char, dist = get_max_distance(pos, list(data.keys()))
        pos = char
        str += char
        cnt += dist
        data[pos] -= 1
        if data[pos] == 0:
            data.pop(pos)
    return cnt


print(part1(data))
print(part2(data))
