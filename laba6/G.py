n, m = map(int, input().split())

if m != n - 1:
    print("NO")
else:
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * (n + 1)
    stack = [1]
    visited[1] = True
    visited_count = 1

    while stack:
        v = stack.pop() 
        for neighbor in adj[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                visited_count += 1
                stack.append(neighbor) 

    if visited_count == n:
        print("YES")
    else:
        print("NO")