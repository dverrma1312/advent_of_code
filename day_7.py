from collections import deque

coordinates = {}
q = deque()

def check_condition(line):
    name, instruction = line.split(" is ", 1)

    if "at" in instruction:
        x, y = map(int, instruction.replace("at ", "").split(","))
        coordinates[name] = (x, y)

    elif "from" in instruction:
        movement, origin = instruction.split(" from ")
        dx, dy = map(int, movement.split(","))

        if origin in coordinates:
            x, y = coordinates[origin]
            coordinates[name] = (x + dx, y + dy)
        else:
            q.append(line)

    elif "between" in instruction:
        first, second = instruction.replace("between ", "").split(" and ")

        if first in coordinates and second in coordinates:
            x1, y1 = coordinates[first]
            x2, y2 = coordinates[second]
            coordinates[name] = ((x1 + x2) / 2, (y1 + y2) / 2)
        else:
            q.append(line)


with open("data.txt", "r") as file:
    data = file.read().splitlines()

for line in data:
    check_condition(line)

def resolve_queue(q):
    while q and "SHOVEL" not in coordinates:
        line = q.popleft()
        check_condition(line)
        
        
resolve_queue(q)
print(q)
print(coordinates.get('SHOVEL'))

        