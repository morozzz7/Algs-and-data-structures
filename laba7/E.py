import heapq

n = int(input())
d, v = map(int, input().split())
m = int(input())
d -= 1; v-= 1

adj = [[] for _ in range(n)]
for _ in range(m):
    a, dep, b, arr = map(int, input().split())
    a -=1; b-= 1
    adj[a].append((dep, b, arr))


time = [float('inf')] * n
time[d] = 0
       
heap = [(0, d)]

while heap:
    t, curr_vertex = heapq.heappop(heap)

    if t > time[curr_vertex]:
        continue           

    for dep, b, arr in adj[curr_vertex]:                      
        
        if dep >= t and arr < time[b]:
            time[b] = arr
            heapq.heappush(heap, (arr, b))

print(time[v] if time[v] != float('inf') else -1)