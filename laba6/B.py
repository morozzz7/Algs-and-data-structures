n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

sources = [j for j in range(n) if all(matrix[i][j] == 0 for i in range(n))]

sinks = [i for i in range(n) if all(matrix[i][j] == 0 for j in range(n))]

print(len(sources))
for i in sources:
    print(i + 1)
print(len(sinks))
for j in sinks:
    print(j + 1)