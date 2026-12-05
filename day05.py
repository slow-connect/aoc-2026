import sys
from itertools import product

data = sys.stdin.read()[:-1]
data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
data = data.split(' ')
data = [d.replace('[', '').replace(']', '') for d in data]

def evaluate_instruction(s, inst):
    if '->' in inst:
        return s.replace(inst[0], inst[-1])
    elif 'bksp' in inst:
        return '0' if len(s) <= 1 else s[:-1]
    elif '/' in inst:
        return str(int(s) // int(inst[-1]))
    elif '*' in inst:
        out = str(int(s) * int(inst[-1]))
        return out if len(out) <= 4 else s
    elif 'oct' in inst:
        out = str(oct(int(s))[2:])
        return out if len(out) <= 4 else s
    else:
        out = s+inst if s != '0' else inst
        return out if len(out) <= 4 else s

def part1(data):
    # I have 9 buttons, with lenght of 3 we only need 9^3 = 729 possibilites to check. We can bf this
    values = set()
    for l in range(4):
        for instructions in product(data, repeat=l):
            s = '0'
            for inst in instructions:
                s = evaluate_instruction(s, inst)
            values.add(int(s))
    values = sorted(values)
    return sum(values)


def part2(data):
    values = set('0')
    for _ in range(2000):
        to_add = set()
        for v in values:
            for inst in data:
                s = evaluate_instruction(v, inst)
                to_add.add(s)
        if len(to_add) == 0:
            break
        else:
            d = len(values)
            values = values.union(to_add)

    return sum([int(v) for v in values])


print(part1(data))
print(part2(data))
