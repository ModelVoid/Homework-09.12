
while True:
    x = int(input(": "))
    if x > 9 or x < 1:
        continue
    else:
        break

symbol = 'ABCDEFGHI'
for i in range(x, 0, -1):
    for j in range(x):
        y = str(i)
        print(symbol[j] + y, end=" ")
    print()
