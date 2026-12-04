with open("data.txt", "r") as f:
    data = f.read().replace("\n", "")

def get_data(data):
    length = 1
    maxlength = len(data)

    while length <= maxlength:
        template = ["0" for _ in range(length)]
        valid = True

        for i in range(0, maxlength, length):
            c = 0

            for j in range(i, min(i + length, maxlength)):
                if data[j] == "?":
                    c += 1
                    continue

                if template[c] == "0":
                    template[c] = data[j]

                elif template[c] != data[j]:
                    valid = False
                    break

                c += 1

            if not valid:
                break

        if valid:
            return length

        length += 1

result = get_data(data)

print(result)