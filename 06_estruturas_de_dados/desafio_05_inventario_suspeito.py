"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:
frutas = ["bananas", "maça", "laranja", "limão", "caju"]

frutas_unicas = set(frutas)

print("Lista sem elementos repetidos: ")
print(frutas_unicas)

aluno = {
    "nome": "Dafne",
    "idade": 15,
    "turma": "DS1"
}

print("\nInfromações dos alunos:", aluno)
print("Nome:", aluno.get("nome"))
print("Idade:", aluno.get("idade"))
print("turma:", aluno.get("turma"))

print("Nota:", aluno.get("nota", "Nota não encontrada"))