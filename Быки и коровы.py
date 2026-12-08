
word1 = input("1: ")
word2 = input("2: ")

bulls = 0
cows = 0

for i in range(len(word1)):
    if word2[i] == word1[i]:
        bulls += 1
    elif word2[i] in word1:
        cows += 1

print(bulls, cows)