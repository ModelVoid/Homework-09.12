
s = input("Имя пользователя: ")
all = set("abcdefghijklmnopqrstuvwxyz0123456789_")

for ch in s:
    if ch not in all:
        print(f"Неверный символ: {ch}")
        break
else:
    print("OK")