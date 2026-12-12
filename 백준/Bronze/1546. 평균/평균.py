N = int(input())
scores = list(map(int, input().split()))[:N]

max_score = max(scores)
new_total = sum(scores) / max_score * 100

print(new_total / N)