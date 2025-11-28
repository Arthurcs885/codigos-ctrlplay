#ZeroDivisionError -> Erro por dividir por zero
#IndexError  -> 

#try -> onde fica o codigo com alguma exceção
#except -> captura a exceção
#else -> executado quando não há erros

#try:
    #numero = int(input("Digite um número"))

#except ValueError:
    #print("Digite apenas números")

#except Exception as e:
    #print("Erro: ", e)
#else:
    #print("O número escolhido foi: ", numero)




# try: 
#     valor = input("Digite uma palavra: ")

# except Exception as e:
#     print("Erro:", e)

# else:
#     print()


# Biblioteca request
# 1 GET 2 Post 3 Put 4 DELETE
try:
    import requests
    resposta = requests.get("https://pokeapi.co/api/v2/pokemon/charizard")

except Exception as e:
    print("Error:", e)


if resposta.status_code == 200:
    dados = resposta.json()
    print("Name: ", dados["name"])
    print("Height: ", dados["height"])

else:
    print("Pokemon não encontrado ")