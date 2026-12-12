with open("data.txt", "r") as file:
    data = file.read().splitlines()

matrix = [list(row) for row in data]

n = len(matrix)
m = len(matrix[0])

base_time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

total_time = 0

for i in range(n):
    for j in range(m):
        if matrix[i][j] in base_time:
            total_time += base_time[matrix[i][j]] * (1 + i + 1000*j)


def check_corner(matrix, r, c):

    up_connect = r > 0 and matrix[r-1][c] in "|F7"
    down_connect = r < n-1 and matrix[r+1][c] in "|LJ"
    left_connect = c > 0 and matrix[r][c-1] in "-FL"
    right_connect = c < m-1 and matrix[r][c+1] in "-7J"

    if up_connect and left_connect:
        return "J"

    elif up_connect and right_connect:
        return "L"

    elif down_connect and left_connect:
        return "7"

    elif down_connect and right_connect:
        return "F"


    up = r == 0 or matrix[r-1][c] in "#-LJ"
    down = r == n-1 or matrix[r+1][c] in "#-F7"
    left = c == 0 or matrix[r][c-1] in "#|7J"
    right = c == m-1 or matrix[r][c+1] in "#|FL"

    if up and left and not down and not right:
        return "F"

    elif up and right and not down and not left:
        return "7"

    elif down and left and not up and not right:
        return "L"

    elif down and right and not up and not left:
        return "J"

    return None


def check_straight(matrix, r, c):

    up = r > 0 and matrix[r-1][c] in "|F7"
    down = r < n-1 and matrix[r+1][c] in "|LJ"

    left = c > 0 and matrix[r][c-1] in "-FL"
    right = c < m-1 and matrix[r][c+1] in "-7J"

    if up and down:
        return "|"

    elif left and right:
        return "-"

    up = r == 0 or matrix[r-1][c] in "#-LJ"
    down = r == n-1 or matrix[r+1][c] in "#-F7"
    left = c == 0 or matrix[r][c-1] in "#|7J"
    right = c == m-1 or matrix[r][c+1] in "#|FL"

    if up and down:
        return "-"

    elif left and right:
        return "|"

    return None


changed = True

while changed:
    changed = False

    for i in range(n):
        for j in range(m):

            if matrix[i][j] == ".":

                shape = check_corner(matrix, i, j)

                if shape is None:
                    shape = check_straight(matrix, i, j)

                if shape is not None:

                    matrix[i][j] = shape

                    total_time += base_time[shape] * (1 + i + 1000*j)

                    changed = True


for row in matrix:
    print("".join(row))

print("Total print time:", total_time)