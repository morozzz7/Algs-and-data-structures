from collections import deque

n = int(input())

matrix = [[0] * (n + 1)]
for _ in range(n):
    row = [0] + list(map(int, input().split()))
    matrix.append(row)

start, end = map(int, input().split())


dist = [-1] * (n + 1)    
parent = [-1] * (n + 1) 

dist[start] = 0
queue = deque([start])

while queue:
    v = queue.popleft()
    if v == end:
        break
    for u in range(1, n + 1):
        if matrix[v][u] == 1 and dist[u] == -1:
            dist[u] = dist[v] + 1
            parent[u] = v 
            queue.append(u)

if dist[end] == -1:
    print(-1)
elif dist[end] == 0:
    print(0)
else:
    print(dist[end])
    
    path = []
    curr = end
    while curr != -1:
        path.append(curr)
        curr = parent[curr]
    
    path.reverse()
    print(*path)
