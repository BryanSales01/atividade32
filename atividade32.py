# O sistema deve ler a média e a frequência do aluno.
# Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário, estará reprovado. Mostre a situação final.

media = float(input("Digite sua Média: "))

if media >= 7:
    print("Resultado: Aprovado.")

else:
    print("Resultado: Reprovado!")

frequencia = int(input("Digite a Porcentagem de Sua Frequência: "))

if frequencia >= 75:
    print("Resultado: Aprovado.")

else:
    print("Resultado: Reprovado!")