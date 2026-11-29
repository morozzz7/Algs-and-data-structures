n, s = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]

start = s - 1
visited = [False] * n
stack = [start]
visited[start] = True
count = 0

while stack:
    el = stack.pop()
    count += 1
    for u in range(n):
        if matrix[el][u] == 1 and not visited[u]:
            visited[u] = True
            stack.append(u)

print(count)