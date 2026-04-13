num_a = int(input("Digite o primeiro número: "))
num_b = int(input("Digite o segundo número: "))

opcao = input(""" 
1 - Operação AND
2 - Operação OR

Escolha entre: """)


if opcao == "1":
    resultado = num_a & num_b
    print(bin(resultado))
else:
    resultado_2 = num_a | num_b
    print(bin(resultado_2))



