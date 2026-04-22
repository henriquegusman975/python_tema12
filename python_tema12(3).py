perguntanotas = int(input("Quantas notas você quer digitar: "))
soma = 0
for i in range(perguntanotas):
    nota = float(input(f"Digite a {i + 1}° nota: "))
    soma = soma + nota

media = soma / perguntanotas

print(f"\nMédia das notas finais: {media:.2f} ")

if media >=7:
    print("APROVADO!!!!!")
else:
    print("Você tá reprovado... VÊ SE MELHORA!")
