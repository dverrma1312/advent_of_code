
from math import isqrt

with open("data.txt", "r") as file:
    data = {}

    for line in file:
        if ":" in line:
            key, value = line.strip().split(":", 1)
            data[key.strip()] = value.strip()

seed = data["Seed"]
start = int(data["Password start"]) + 100_000_000_000_000
length = int(data["Password length"])


def get_char(pos):
    m = len(seed)

    while pos > m:

        x = pos - m

        # Find the step at which this position was created
        n = (isqrt(8 * x + 1) - 1) // 2

        if n * (n + 1) // 2 < x:
            n += 1

        # Length before step n
        previous_length = m + (n - 1) * n // 2

        # Position inside the appended portion
        offset = pos - previous_length

        # Map backwards to the previous string
        pos = 2 * n - offset

    return seed[pos - 1]


password = ""

for pos in range(start, start + length):
    password += get_char(pos)

print("Password:", password)
