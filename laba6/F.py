def has_cycle(n, matrix):
    state = [0] * n
    for s in range(n):
        if state[s] != 0:
            continue
        stack = [(s, 0)]
        state[s] = 1
        while stack:
            v, i = stack.pop()
            if i < n:
                stack.append((v, i + 1))
                if matrix[v][i] == 1:
                    if state[i] == 1:
                        return True
                    if state[i] == 0:
                        state[i] = 1
                        stack.append((i, 0))
            else:
                state[v] = 2
    return False


n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
print(1 if has_cycle(n, matrix) else 0)


