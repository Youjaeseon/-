N = int(input())
words = []

for i in range(N):
    w = input().strip()
    if w not in words:
        words.append(w)

words.sort()
words.sort(key=len)

for w in words:
    print(w)