"""
EXERCÍCIO 02: Tupla de Coordenadas e Imutabilidade
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma tupla com as cidades ("Tianguá", "São Benedito").
Tente alterar a posição 1 e use try-except para capturar o TypeError,
exibindo uma mensagem explicativa sobre imutabilidade.
"""

# TODO: Desenvolva o algoritmo abaixo:
cidades = ("Tiangua", "São Benedito")

print(f"tupla original: {cidades}")

try:
    cidades[1] = "Viçosa do Ceará"
except TypeError:
    print("Error: Não é possivel modificar a tupla")
    print("Tuplas são imutaveis, portanto não há como alteralas")