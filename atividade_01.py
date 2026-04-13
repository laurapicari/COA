num_a = int(input("Digite o primeiro número: "))
num_b = int(input("Digite o segundo número: "))

resultado_and =  num_a & num_b
resultado_or =  num_a | num_b

binario = bin(resultado_and)
binario_or = bin(resultado_or)

print(f"""Resultado and: {resultado_and}
Resultado or: {resultado_or}""")

print(f"Binario and: {binario}")
print(f"Binario or: {binario_or}")







