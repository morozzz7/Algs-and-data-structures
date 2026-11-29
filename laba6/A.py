
n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

cond = True

for i in range(n):
    if matrix[i][i] != 0:
        cond = False
        break
    for j in range(n):
        if matrix[i][j] != matrix[j][i]:
            cond = False
            break

print('YES' if cond else 'NO')
