n = int(input(": "))

for i in range(1, n + 1):
    line = input(": ")
    for j in range(len(line) - 2):
        if line[j] == "к" and line[j + 1] == "о" and line[j + 2] == "т":
            print(i, j + 1)
            break