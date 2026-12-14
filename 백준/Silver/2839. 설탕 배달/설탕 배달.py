N = int(input())
s, l = 3, 5

count = N // l  

while count >= 0:
    p = N - (count * l)

    if p % s == 0:
        count += p // s
        print(count)
        break

    count -= 1

else:
    print(-1)