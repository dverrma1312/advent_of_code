
from collections import deque
from fractions import Fraction

coordinates = {}
q = deque()


def assign(name, point):
    point = tuple(Fraction(v) for v in point)

    if name not in coordinates:
        coordinates[name] = point
        return True

    return False


def check_condition(line):
    name, instruction = line.split(" is ", 1)

    if instruction.startswith("at "):
        x, y = map(int, instruction.replace("at ", "").split(","))
        return assign(name, (x, y))

    elif " from " in instruction:
        movement, origin = instruction.split(" from ")
        dx, dy = map(int, movement.split(","))

        if origin in coordinates:
            x, y = coordinates[origin]
            return assign(name, (x + dx, y + dy))

        elif name in coordinates:
            x, y = coordinates[name]
            return assign(origin, (x - dx, y - dy))

    elif instruction.startswith("between "):
        first, second = instruction.replace("between ", "").split(" and ")

        if first in coordinates and second in coordinates:
            x1, y1 = coordinates[first]
            x2, y2 = coordinates[second]
            return assign(name, ((x1 + x2) / 2, (y1 + y2) / 2))

        elif name in coordinates and first in coordinates:
            x, y = coordinates[name]
            x1, y1 = coordinates[first]
            return assign(second, (2*x - x1, 2*y - y1))

        elif name in coordinates and second in coordinates:
            x, y = coordinates[name]
            x2, y2 = coordinates[second]
            return assign(first, (2*x - x2, 2*y - y2))

    return False


with open("data.txt", "r") as file:
    data = file.read().splitlines()


for line in data:
    if not check_condition(line):
        q.append(line)


def resolve_queue(q):
    while q:
        changed = False
        old_length = len(q)

        for _ in range(old_length):
            line = q.popleft()

            if not check_condition(line):
                q.append(line)
            else:
                changed = True

        if not changed:
            break


resolve_queue(q)


def show(name):
    if name not in coordinates:
        return None

    return tuple(
        int(v) if v.denominator == 1 else float(v)
        for v in coordinates[name]
    )


print("KRWMH:", show("KRWMH"))
print("X:", show("X"))
print("SHOVEL:", show("SHOVEL"))
print("Unresolved rules:", len(q))
