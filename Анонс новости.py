max_len = int(input(": "))
n = int(input("Количество новостей: "))

for _ in range(n):
    title = input(": ")
    if len(title) > max_len:
        title = title[:max_len - 3] + "..."
    print(title)