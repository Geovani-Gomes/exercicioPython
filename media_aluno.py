# Exercício 3 — Média do aluno com lógica
# Peça o nome e três notas.
# Calcule a média.
# Mostre se o aluno foi aprovado (média ≥ 7).

nome_aluno = input("Digite o seu nome: ")
n1 = float(input("Digite a sua primeira nota: "))
n2 = float(input("Digite a sua segunda nota: "))
n3 = float(input("Digite a sua terceira nota: "))

media_aluno = (n1 + n2 + n3) / 3

print(f"\nAluno: {nome_aluno}")
print(f"Média: {media_aluno}")

if media_aluno >= 7:
    print("Situação: Aprovado")
else:
    print("Situação: Reprovado")