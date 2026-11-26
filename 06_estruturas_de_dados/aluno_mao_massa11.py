# TODO: Crie a matriz 2x2 e calcule a soma
matriz = [
    [1, 2],
    [3, 4]
]

# Escreva a lógica de soma aqui
soma = 0

for linha in matriz:
    for numero in linha:
        soma += numero
print(f"A soma dos elementos é: {soma}")