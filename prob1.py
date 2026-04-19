
# PROBLEMA 1 

# precisamos escrever um programa que pegue duas notas aleatórias de 0 a 10 e calcula uma média entre elas. 

# nota1 =  float(input("digite sua primeira nota do boletim :"))
# nota2 =  float(input("digite sua segunda nota do boletim :"))

# media = (nota1 + nota2) /2 
# print(media)

#---------------------------------------------------------------------------------
# PROBLEMA 2 
# USANDO WHILE

# produtos = int(input("Digite a quantidade de produtos que vc precisa : "))
# cont = 0            # o contador inicial começa com o valor de 0

# while produtos > cont:                # enquanto produto for maior que o cont
#     print(f"\nProduto adicionado {cont}")     #
#     cont += 1 


#-------------------------------------------------------------------------------- 
# pelo que eu estou notando aqui, o RANGE() faz o papel de contador e repetidor já
# USANDO O LAÇO FOR 


# lista = int(input("\n\ndigite um número qualquer :  "))

# for i in range(lista):               # enquanto o i for menor(<) que lista 
#    print("\nLista")                     # imprima a palavra lista


#-------------------------------------------------------------------------------- 
# EXERCÍCO 1 - LISTA SLIDES 

# while True:
#     print("Olá, Mundo")

#     resposta = input("Deseja exibir novamente? (s/n): ")

#     if resposta == "n":
#         print("Fim")
#         break

#-------------------------------------------------------------------------------- 
# EXERCÍCO 2 - LISTA SLIDES 

# for i in range(0,101,10):           # o codigo começa sendo 0 = começa no zero
#                                     # 101 = vai até o 100, pois o final é exclusivo 
#     print(i)                        # 10 = mostra o compasso de soma, vai de 10 em 10

#-------------------------------------------------------------------------------- 
# EXERCÍCO 3 - LISTA SLIDES 

# fazer um programa que recebe um numero n e que exiba a tabuada deste numero do 0 ao 25

# numero_n = int(input("Digite um número qualuqer : "))

# for i in range(0, 26):
#     print(f"{numero_n} X {i} = {numero_n*i} " )


# #Temos sempre que lebrar da ordem de um RANGE(inicio, fim, compasso)

# var = int(input("Digite um n qualquer : "))

# for i in range(0,51):
#     print(f"N mult: {var} X {i} = {var * i}")

#     #Sempre colocamos um número a mais no final do que queremos

#-------------------------------------------------------------------------------- 
# EXERCÍCO 4 - LISTA SLIDES 

# num1 = float(input("Digite um número : "))
# num2 = float(input("Digite um número : "))
# num3 = float(input("Digite um número : "))
# num4 = float(input("Digite um número : "))
# num5 = float(input("Digite um número : "))

# soma = (num1 + num2 + num3 + num4 + num5)
# print(f"Sua soma é de {soma}")

#-------------------------------------------------------------------------------- 
# EXERCÍCO 5 - LISTA SLIDES 

# num1 = float(input("Digite um número : "))
# num2 = float(input("Digite um número : "))
# num3 = float(input("Digite um número : "))
# num4 = float(input("Digite um número : "))
# num5 = float(input("Digite um número : "))

# lista = []                      # peagamos os números via input e dps jogamos em uma lista

# lista.append(num1)
# lista.append(num2)
# lista.append(num3)
# lista.append(num4)
# lista.append(num5)

# maior = lista[0]

# # FORMA AUTOMÁTICA DE SABER O MAIOR NÚMERO 

# print(f"Os números informado foram : {lista}")
# maior = max(lista)
#                             # A função max ela sempre nos indica o maior n na lista
# print(maior)


#-------------------------------------------------------------------------------- 
# EXERCÍCO 6 - LISTA SLIDES 


# Construir um cod que seja capaz de exibir todos os valores pares entre 2 e um valor fornecido pelo usuário

# n = int(input("Digite um valor : "))

# for i in range(0,n+2,2):        # eu add um n + 2para ele contar o número final que digitamos
#     print(i)

# digitamos 200, mas se o n estiver sozinho no range ele só conta até 198
# se o n estiver com +2 ele conta o 200, pois seria um número par tbm pela lógica 

#-------------------------------------------------------------------------------- 
# EXERCÍCO 7 - LISTA SLIDES 


# num1 = int(input("por favor digite um número positivo e inteiro: "))

# while num1 <= 0:
#     print("Número inválido")
#     num1 = int(input("Digite novamente este número : "))

# soma = 0

# for i in range(1,num1+1):         # o 1 = inicia no um // num1+1 = número input mais 1 para definir ele mesmo no final // 1 = compasso de soma
#     soma += i                     # aqui ele faz com que os número se somem entre eles
#     print(soma)


#-------------------------------------------------------------------------------- 
# EXERCÍCO 8 - LISTA SLIDES 

# n = int(input("Digite um número qualquer: "))

# while n <= 0:
#     print("Número inválido")

# for i in range(1,n+1,1):
#     if n % i == 0:                  # aqui ele começa a testar todos números para achar os divisores
#         print(i)


#-------------------------------------------------------------------------------- 
# EXERCÍCO 9 - LISTA SLIDES 


for n in range(2, 2001):  # de 2 até 2000
    eh_primo = True

    for i in range(2, n):  # testa divisores
        if n % i == 0:
            eh_primo = False
            break  # já sabemos que não é primo

    if eh_primo:
        print(n)
    


















