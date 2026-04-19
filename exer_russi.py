
#----------------------------------------------------------------------------
# EXERCÍCIO 1 


# n = int(input("Digite um número inteiro qualquer : "))

# for i in range(0,n+1):
#     print(i)

#----------------------------------------------------------------------------
# EXERCÍCIO 2

# nota_um = float(input("Digite sua nota aqui por favor : "))
# nota_dois = float(input("Digite sua nota aqui por favor : "))

# soma_media = (nota_um + nota_dois) /2
# print(soma_media)


#----------------------------------------------------------------------------
# EXERCÍCIO 3

# prod = int(input("digite a quantidade de produtos : "))

# for i in range(0, prod+1):
#     print(f"{i} - produto")

#----------------------------------------------------------------------------
# EXERCÍCIO 4


# while True:
#     print("Hello, world")
#                                                                 # para exemplificar: enquanto o primiero comando for verdade ele mantém e não avança criando um LOOP
#     rep_msg = input("Gostaria de continuar s/n ? ")             # Quando ele identifica que o comando "certo" para dar errado foi dado ele avança

#     if rep_msg == "n":
#         print("Código inválido")

#----------------------------------------------------------------------------
# EXERCÍCIO 5

# for i in range(0,100+1,10):
#     print(i)


#----------------------------------------------------------------------------
# EXERCÍCIO 6

# n = int(input("Digite um n qualquer : "))

# for i in range(0,25+1):
#     print(n*i)

#----------------------------------------------------------------------------
# EXERCÍCIO 7

# n_um = float(input("Digite um número qualquer : "))
# n_dois = float(input("Digite um número qualquer : "))
# n_tres = float(input("Digite um número qualquer : "))
# n_quatro = float(input("Digite um número qualquer : "))
# n_cinco = float(input("Digite um número qualquer : "))

# soma_geral = (n_um + n_dois + n_tres + n_quatro + n_cinco)
# print(f"A soma geral de seys númmeros digitados são de : {soma_geral}")

#----------------------------------------------------------------------------
# EXERCÍCIO 8

# n_um = float(input("Digite um número qualquer : "))
# n_dois = float(input("Digite um número qualquer : "))
# n_tres = float(input("Digite um número qualquer : "))
# n_quatro = float(input("Digite um número qualquer : "))
# n_cinco = float(input("Digite um número qualquer : "))

# lista = []

# lista.append(n_um)
# lista.append(n_dois)
# lista.append(n_tres)
# lista.append(n_quatro)
# lista.append(n_cinco)



# print(f"Os números informados foram : {lista}")
# maior = max(lista)
# print()
# print(f"O maior número entre eles é o : {maior}")

#----------------------------------------------------------------------------
# EXERCÍCIO 9

# valor = int(input("Digite um númeoro qualquer : "))

# for i in range(2,valor+1,2):
#     print(i)
    
#----------------------------------------------------------------------------
# EXERCÍCIO 10

# n = int(input("Digite um número : "))

# while n <= 0:
#     print("Número inválido")
#     break

#                     # Só vai funcionar se a operação for estiver fora do while, 
#                     # se estiver dentro do while vai fazer um LOOP infinito
# soma = 0
    
# for i in range(1,n+1):
#     soma += i 
#     print(soma)

#----------------------------------------------------------------------------
# EXERCÍCIO 11

# n = int(input("Digite um número qualquer : "))

# while n <=0:
#     print("número inválido, tente outro vez em seguida")
    

# for i in range(1,n+1,1):
#     if n % i == 0:
#         print(i)

#----------------------------------------------------------------------------
# EXERCÍCIO 12

for n in range(2,2000+1):
    eh_primo = True

    for i in range(2, n):
        if n % i == 0:
            eh_primo = False
            break

    if eh_primo:
        print(n)





















































