# Atividade POO
# -----------------------------------------------------------------------------

print(" --- Análise das Notas --- \n")

# Lista para armazenar as notas
notas = []

# 1 - Leitura das notas (encerra quando digitar -1)
print("Digite as notas dos alunos (digite -1 para encerrar):")
while True:
    nota = float(input("Nota: "))
    if nota == -1:
        break
    notas.append(nota)

print("\n--- RESULTADOS ---\n")

# a) Quantidade de valores lidos
quantidade = len(notas)
print(f"a) Quantidade de valores lidos: {quantidade}")

# b) Valores na ordem em que foram informados
print(f"\nb) Valores na ordem informada:")
for i, nota in enumerate(notas, 1):
    print(f"   {i}º valor: {nota}")

# c) Valores na ordem inversa
print(f"\nc) Valores na ordem inversa:")
for i, nota in enumerate(reversed(notas), 1):
    print(f"   {i}º valor: {nota}")

# d) Soma dos valores
soma = sum(notas)
print(f"\nd) Soma dos valores: {soma}")

# e) Média dos valores
media = soma / quantidade if quantidade > 0 else 0
print(f"\ne) Média dos valores: {media:.2f}")

# f) Quantidade de valores acima da média
acima_media = sum(1 for nota in notas if nota > media)
print(f"\nf) Quantidade de valores acima da média: {acima_media}")

# g) Quantidade de valores abaixo de 7
abaixo_sete = sum(1 for nota in notas if nota < 7)
print(f"\ng) Quantidade de valores abaixo de 7: {abaixo_sete}")

# h) Encerramento
print("\n--- PROGRAMA ENCERRADO ---")