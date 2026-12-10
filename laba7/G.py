n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
cycle = False
dist = [[float('inf') if w == -1 else w for w in row] for row in matrix]

for k in range(n):
    for i in range(n):
        if dist[i][k] == float('inf'):
            continue
        for j in range(n):
            if dist[k][j] == float('inf'):
                continue
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

for i in range(n):
    if dist[i][i] < 0:
        cycle = True; break

print(min(dist[i][j] for i in range(n) for j in range(n) if i != j) if not cycle else -1)

