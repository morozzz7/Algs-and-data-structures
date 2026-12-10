import heapq

n, s, f = map(int, input().split())
s -= 1
f -= 1  

matrix = [list(map(int, input().split())) for _ in range(n)]

distances = [float('inf')] * n
distances[s] = 0

used = [False] * n  
parent = [-1] * n       
heap = [(0, s)]

while heap:
    cur_dist, curr_vertex = heapq.heappop(heap)

    if cur_dist > distances[curr_vertex]:
        continue           

    if used[curr_vertex]: 
        continue
    used[curr_vertex] = True

    for to in range(n):                      
        w = matrix[curr_vertex][to]          
        if w == -1:                          
            continue
        new_dist = cur_dist + w
        if new_dist < distances[to]:
            distances[to] = new_dist
            parent[to] = curr_vertex
            heapq.heappush(heap, (new_dist, to))

if distances[f] == float('inf'):
    print(-1)
else:
    path = []
    cur = f
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    print(' '.join(str(v + 1) for v in path))