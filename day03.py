import sys

data = sys.stdin.read()[:-1]
data = data.split('\n')


def part1(data):
    cnt = 0
    h, w = len(data), len(data[0])
    for x in range(h):
        for y in range(w):
            if data[x][y] == '#':
                for i in range(1, min(h-x, w-y)):
                    if data[x][y + i] == '#' and data[x + i][y+ i] == '#' and data[x + i][y] == '#':
                        cnt += 1
    return cnt

def calculate_positions(p1, p2):
    diff_vector = p2 - p1
    p3 = p2 + diff_vector * complex(0,-1)
    p4 = p3 - diff_vector
    return p3, p4

def part2(data):
    h, w = len(data), len(data[0])
    cnt = 0
    visited_tupples = set()
    positions = [complex(x,y) for x in range(h) for y in range(w) if data[x][y] == '#']
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            if (positions[i], positions[j]) not in visited_tupples and (positions[j], positions[i]) not in visited_tupples:
                p1, p2 = calculate_positions(positions[i], positions[j])
                if p1 in positions and p2 in positions:
                    visited_tupples.add((p1, p2))
                    cnt += 1
    return cnt
print(part1(data))
print(part2(data))
