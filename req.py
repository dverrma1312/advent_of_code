with open("data.txt", "r") as file:
    data = file.read().split("\n")
    
def get_data(data):
    result = 0
    n =len(data)
    m = len(data[0])
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                for k in range(j+1, m):
                    if i+(k-j) >= n:
                        break
                    if data[i][k] == "#" and data[i + (k-j)][k] == "#" and data[i + (k-j)][j] == "#":
                        result += 1
    return result
    
print(get_data(data))
