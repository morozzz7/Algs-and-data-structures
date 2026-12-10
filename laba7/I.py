n, m = map(int, input().split())

dist = [[float('inf')] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    s, e, l = map(int, input().split())
    s -=1; e-= 1
    dist[s][e] = dist[e][s] = l

for k in range(n):
    for i in range(n):
        if dist[i][k] == float('inf'):
            continue
        for j in range(n):
            if dist[k][j] == float('inf'):
                continue
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

best_vertex = -1
best_ecc = float('inf')

for i in range(n):
    reachable = [dist[i][j] for j in range(n) if i != j and dist[i][j] != float('inf')]
    if not reachable:
        if n == 1:
            best_vertex = 0
        continue
    ecc = max(reachable)
    if ecc < best_ecc or (ecc == best_ecc and (best_vertex == -1 or i < best_vertex)):
        best_ecc = ecc
        best_vertex = i

print(best_vertex + 1)

