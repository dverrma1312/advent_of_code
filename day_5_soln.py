def giveresult(value, a):
    if a == "bksp":
        if value == "0":
            return value
        if len(value) == 1:
            return "0"
        value = value[:-1]
        return value

    elif a.isdigit():
        if value == "0":
            return a
        value = value + a
        return value

    elif a == "oct":
        value = str(int(oct(int(value)).replace("0o", "")))
        return value

    elif a[0] == "*":
        value = str(int(value) * int(a[1:]))
        return value

    elif a[0] == "/":
        value = str(int(value) // int(a[1:]))
        return value

    elif a[1:3] == "->":
        value = value.replace(a[0], a[3])
        return value


with open("data.txt", "r") as file:
    data1 = file.read().split(" ")
    data = list(map(lambda a: a[1:-1], data1))
    
answer = {"0"}
current = ["0"]

while current:
    new_current = []
    for value in current:
        for a in data:
            new_value = giveresult(value, a)
            if len(new_value) > 4:
                continue
            if new_value not in answer:
                answer.add(new_value)
                new_current.append(new_value)
    current = new_current
    


print(sum(map(int, answer)))