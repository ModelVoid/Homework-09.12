n = int(input(": "))

for _ in range(n):
    advice = input("Советы: ")
    if advice[:3] == "не " or advice[:3] == "Не ":
        advice = advice[3:]
    print(advice)