"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:
alunos_web = {"Carlos", "Margarida", "Julia", "Daniel"}
alunos_banco = {"Carlos", "Valentina", "Julia", "Clara"}

print(f"Alunos da web: {alunos_web}")
print(f"Alunos do banco: {alunos_banco}")

print("Interseção:", alunos_banco & alunos_web)
print("Diferença:", alunos_web - alunos_banco)