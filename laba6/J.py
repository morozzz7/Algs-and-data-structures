import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])
m = int(input_data[1])

edges = []
idx = 2
for _ in range(m):
    u = int(input_data[idx])
    v = int(input_data[idx + 1])
    edges.append((u, v))
    idx += 2

pos = [0] * (n + 1)
for i in range(n):
    vertex = int(input_data[idx + i])
    pos[vertex] = i

for u, v in edges:
    if pos[u] > pos[v]:
        print("NO")
        sys.exit()

print("YES")

