
with open("data.txt", "r") as file:
    data = file.read().split("\n")

see = {}

for a in data:
    checkpoint = 0

    for q in range(len(a)):
        if a[q] == '-':
            first = a[:q]

            if first not in see:
                see[first] = []

            checkpoint = q

        if a[q] == ',' or q == len(a) - 1:
            number = a[checkpoint+1:q+1] if a[q] != ',' else a[checkpoint+1:q]

            see[first].append(number)

            if number not in see:
                see[number] = []

            see[number].append(first)

            checkpoint = q


def remove_nodes(see):
    while len(see) > 1:
        remove = []

        for node in see:
            if len(see[node]) < 4:
                remove.append(node)

        if not remove:
            break

        for node in remove:
            if node not in see:
                continue

            for neighbour in see[node]:
                if neighbour in see:
                    see[neighbour].remove(node)

            del see[node]

    return see


see = remove_nodes(see)

print(see)
