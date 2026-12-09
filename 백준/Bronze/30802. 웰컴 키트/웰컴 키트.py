N = int(input())
S, M, L, XL, XXL, XXXL = map(int, input().split())
T, P = map(int, input().split())

count = 0

for i in [S, M, L, XL, XXL, XXXL]:
    count += i // T

    if i % T != 0:
        count += 1

print(count)
print(N // P, N % P)