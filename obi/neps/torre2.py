import sys

dados = list(map(int, sys.stdin.buffer.read().split()))
n = dados[0]
mat = [dados[1 + i * n : 1 + (i + 1) * n] for i in range(n)]

somas_linhas = [sum(linha) for linha in mat]
somas_cols = [sum(col) for col in zip(*mat)]

peso_max = max(
    somas_linhas[i] + somas_cols[j] - 2 * mat[i][j]
    for i in range(n)
    for j in range(n)    
)

print(peso_max)