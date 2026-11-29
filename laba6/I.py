import sys
from collections import deque

n, x1, y1, x2, y2 = map(int, sys.stdin.read().split())

moves = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2), (1, 2), (2, -1), (2, 1)
]

dist = [[-1] * (n + 1) for _ in range(n + 1)]
parent = [[None] * (n + 1) for _ in range(n + 1)]

dist[x1][y1] = 0
queue = deque([(x1, y1)])

while queue:
    x, y = queue.popleft()
    
    if x == x2 and y == y2:
        break
        
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 1 <= nx <= n and 1 <= ny <= n and dist[nx][ny] == -1:
            dist[nx][ny] = dist[x][y] + 1
            parent[nx][ny] = (x, y)
            queue.append((nx, ny))

print(dist[x2][y2])

path = []
curr = (x2, y2)
while curr is not None:
    path.append(curr)
    cx, cy = curr
    curr = parent[cx][cy]

path.reverse()

for px, py in path:
    print(px, py)
