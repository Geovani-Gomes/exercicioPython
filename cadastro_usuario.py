# Exercício 1 — Cadastro básico
# Crie um arquivo chamado `cadastro_usuario.py` que:
# Peça: nome, idade, altura e cidade.
# Exiba um resumo com os dados digitados


nome_completo = input("digite o seu nome completo: ")
idade = int(input("Digite a sua idade: "))
altura = float(input("Digite a sua altura: "))
cidade = (input("Digite o nome de sua cidade: "))

print("\nResumo dos dados: ")
print("Nome:", nome_completo)
print("Idade:", idade, "anos")
print("Altura:",altura, "m")
print("Cidade:", cidade)
