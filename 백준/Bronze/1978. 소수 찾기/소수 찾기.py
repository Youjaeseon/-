N = int(input())
numbers = list(map(int, input().split()))
count = 0

for j in range(N):
    x = numbers[j]

    if x == 1:
        continue

    for i in range(2, x):
        if x % i == 0:
            break
    else:
        count += 1

print(count)