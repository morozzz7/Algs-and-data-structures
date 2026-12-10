n = int(input())
dist = [list(map(int, input().split())) for _ in range(n)]

for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = dist[i][j] or (dist[i][k] and dist[k][j])

for row in dist:
    print(*row)



