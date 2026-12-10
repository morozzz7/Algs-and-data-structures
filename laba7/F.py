n, s, t = map(int, input().split())
s -= 1; t -= 1
matrix = [list(map(int, input().split())) for _ in range(n)]

dist = [[float('inf') if w == -1 else w for w in row] for row in matrix]

for k in range(n):
    for i in range(n):
        if dist[i][k] == float('inf'):
            continue
        for j in range(n):
            if dist[k][j] == float('inf'):
                continue
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

print(dist[s][t] if dist[s][t] != float('inf') else -1)

