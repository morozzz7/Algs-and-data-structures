n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v = map(int, input().split())
    g[u].append(v)
    g[v].append(u)

vis = [False] * (n + 1)
comps = []
for s in range(1, n + 1):
    if not vis[s]:
        vis[s] = True
        st, comp = [s], []
        while st:
            v = st.pop()
            comp.append(v)
            for u in g[v]:
                if not vis[u]:
                    vis[u] = True
                    st.append(u)
        comps.append(comp)

print(len(comps))
for c in comps:
    print(len(c)); print(*c)
