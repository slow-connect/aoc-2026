import sys

data = sys.stdin.read()[:-1]
# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""
data = data.split('\n')

def loc_from_data(l, locs):
    l = l.split(' ')
    id = l[0]
    if l[2] == 'at':
        x, y = l[-1].split(',')
        return id, (int(x), int(y))
    elif l[-2] == 'from':
        dx, dy = l[2].split(',')
        x, y = locs[l[-1]]
        return id, (x + int(dx), y + int(dy))
    else:
        p1, p2 = l[-3], l[-1]
        x1, y1 = locs[p1]
        x2, y2 = locs[p2]
        return id, (x1 + (x2 - x1) // 2, y1 + (y2 - y1) // 2)

def sort_data(data):
    lst = [l for l in data if 'at' in l]
    idx_in_lst = [l.split(' ')[0] for l in lst]
    remaining = [l for l in data if 'at' not in l]
    remaining_len = len(remaining)
    while(len(remaining) > 0):
        for l in remaining:
            if 'from' in l and l.split(' ')[-1] in idx_in_lst:
                lst.append(l)
                idx_in_lst.append(l.split(' ')[0])
                remaining.remove(l)
            if 'between' in l and l.split(' ')[-1] in idx_in_lst and l.split(' ')[-3] in idx_in_lst:
                lst.append(l)
                idx_in_lst.append(l.split(' ')[0])
                remaining.remove(l)
        if remaining_len == len(remaining):
            return lst
        remaining_len = len(remaining)
    return lst


def part1(data):
    data = sort_data(data)
    locations = {}
    for l in data:
        id, loc = loc_from_data(l, locations)
        locations[id] = loc
    # for k, v in locations.items():
    #     print(k, v)
    answer = f"{locations['SHOVEL'][0]},{locations['SHOVEL'][1]}"
    return answer


def part2(data):
    data = sort_data(data)
    locations = {}
    for l in data:
        id, loc = loc_from_data(l, locations)
        locations[id] = loc
    # for k, v in locations.items():
    #     print(k, v)

    return


print(part1(data))
print(part2(data))
