import sys #Biblioteca que mexe com o interpretador do Python
# GANHO DE MEMÓRIA

dados = list(map(int, sys.stdin.buffer.read().split()))
n = dados[0]
mat = [dados[1 + i * n : 1 + (i + 1) * n] for i in range(n)]

soma_linha = [sum(linha) for linha in mat]
soma_col = [sum(col) for col in zip(*mat)]

#ZIP TRANSPÕE: TRANSFORMA COLUNA EM LINHA

max_peso = max(
    soma_linha[i] + soma_col[j] - 2 * mat[i][j]
    for i in range(n)
    for j in range(n)
)

print(max_peso)