matriz = [
    [int(input()), int(input()), int(input())], 
    [int(input()), int(input()), int(input())], 
    [int(input()), int(input()), int(input())]
]

cont = 0
somas = []

diagonal1 = []
diagonal2 = []
for i in range(3):
    somas.append(sum(matriz[i])) #Soma linhas
    for j in range(3):
        somas.append(matriz[0][j] + matriz[1][j] + matriz[2][j]) #Soma colunas

        if i == j:
            diagonal1.append(matriz[i][j])
        if (i == 2 and j == 0) or (i == 0 and j == 2):
            diagonal2.append(matriz[i][j])
diagonal2.append(matriz[1][1])

somas.extend([sum(diagonal1), sum(diagonal2)])
if len(set(somas)) == 1:
    print("SIM")
else:
    print("NAO")