N = int(input())
total = 1

for i in range(1, N + 1):
    total *= i

s = str(total)
count = 0

for ch in s[::-1]:
    if ch == '0':
        count += 1
    else:
        break

print(count)