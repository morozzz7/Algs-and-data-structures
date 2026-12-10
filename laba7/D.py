import heapq

n = int(input())
price = list(map(int, input().split()))
m = int(input())

adj = [[] for _ in range(n)]
for _ in range(m):
    a, b = map(int, input().split())
    a -= 1; b -=1 
    adj[a].append(b)
    adj[b].append(a)

s, f = 0, n - 1

distances = [float('inf')] * n
distances[s] = 0

used = [False] * n         
heap = [(0, s)]

while heap:
    cur_dist, curr_vertex = heapq.heappop(heap)

    if cur_dist > distances[curr_vertex]:
        continue           

    if used[curr_vertex]: 
        continue
    used[curr_vertex] = True

    for to in adj[curr_vertex]:                      
        w = price[curr_vertex]
        new_dist = cur_dist + w
        if new_dist < distances[to]:
            distances[to] = new_dist
            heapq.heappush(heap, (new_dist, to))

print(distances[f] if distances[f] != float('inf') else -1)

