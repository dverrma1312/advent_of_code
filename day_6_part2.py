
from collections import deque

with open("data.txt", "r") as file:
    data = file.read().splitlines()

see = {}

# Build undirected adjacency list
for line in data:
    if not line.strip():
        continue

    first, rest = line.split("-", 1)

    see.setdefault(first, set())

    for number in rest.split(","):
        see.setdefault(number, set())
        see[first].add(number)
        see[number].add(first)


# Find the four corners
corners = [node for node in see if len(see[node]) == 2]

if len(corners) != 4:
    raise ValueError(f"Expected 4 corners, found {len(corners)}")


# BFS to calculate shortest distances
def bfs(start):
    dist = {start: 0}
    q = deque([start])

    while q:
        current = q.popleft()

        for neighbour in see[current]:
            if neighbour not in dist:
                dist[neighbour] = dist[current] + 1
                q.append(neighbour)

    return dist


# Pick any corner as the origin
origin = corners[0]
d0 = bfs(origin)

# The farthest corner is diagonally opposite
opposite = max(
    (c for c in corners if c != origin),
    key=lambda c: d0[c]
)

# The remaining two corners are adjacent to the origin
adjacent = [c for c in corners if c != origin and c != opposite]

corner_x, corner_y = adjacent

dx = bfs(corner_x)
dy = bfs(corner_y)

width = d0[corner_x]
height = d0[corner_y]


# Calculate local coordinates of every light
local = {}

for node in see:

    x = d0[node] - dx[node] + width
    y = d0[node] - dy[node] + height

    if x % 2 != 0 or y % 2 != 0:
        raise ValueError("Invalid grid coordinates")

    local[node] = (x // 2, y // 2)


# Known absolute coordinates
anchors = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35)
}

# All possible rotations and reflections
transforms = [
    (1, 0, 0, 1),
    (1, 0, 0, -1),
    (-1, 0, 0, 1),
    (-1, 0, 0, -1),
    (0, 1, 1, 0),
    (0, 1, -1, 0),
    (0, -1, 1, 0),
    (0, -1, -1, 0)
]

solution = None

for a, b, c, d in transforms:

    x1, y1 = local['1']

    # Translation required to position ID 1
    tx = 47 - (a*x1 + b*y1)
    ty = 30 - (c*x1 + d*y1)

    def convert(node):
        x, y = local[node]
        return (
            tx + a*x + b*y,
            ty + c*x + d*y
        )

    # Check whether IDs 2 and 3 also match
    if convert('2') == anchors['2'] and convert('3') == anchors['3']:
        solution = convert
        break

if solution is None:
    raise ValueError("Could not determine grid orientation")

print("ID 2026:", solution('2026'))
