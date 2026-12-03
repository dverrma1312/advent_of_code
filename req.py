with open("data.txt", "r") as file:
    data = file.read().split("\n")
    
def get_data(data):
    result = 0
    n = len(data)
    m = len(data[0])
    new_data = set()
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                new_data.add((i, j))
    while new_data:
        a, b = new_data.pop()
        for i,j in new_data:
            dx = i - a  
            dy = j - b
            first = (a - dy, b + dx)
            second = (i - dy, j + dx)
            if first in new_data and second in new_data:
                result += 1
    return result

print(get_data(data))
    
                

