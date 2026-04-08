
nome_completo = input("Digite seu nome completo: ") #input() é uma função que mostra uma mensagem e espera que o usuário digite algo.
idade = int(input("Digite sua idade: ")) 
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

print("\nResumo do Cadastro:") #\n é uma quebra de linha 
print("Nome:", nome_completo)
print("Idade:", idade, "anos")
print("Peso:", peso, "kg")
print("Altura:", altura, "m")