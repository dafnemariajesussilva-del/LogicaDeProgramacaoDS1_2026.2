"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
equipe = {
    "105" : "Líder",
    "106" : "Desing",
    "107" : "Programador"
}

matricula = input("Digite sua matricula: ")
if matricula in equipe:
    print(f"Cargo cadastrado: ", equipe[matricula])
else:
    print("matricula não encontrada")
