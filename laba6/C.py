n, m = map(int, input().split())
pairs = set()
for _ in range(m):
    u, v = map(int, input().split())
    pairs.add((min(u, v), max(u, v)))

print("YES" if len(pairs) == n * (n - 1) // 2 else "NO")