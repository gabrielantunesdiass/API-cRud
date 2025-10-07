'''
Esta é uma aplicação de portfólio. Arquivo 1.

Neste trabalho, será discutida a obtenção de dados através de uma API Open Source,
chamada PokeAPI. Para entender o processo detalhadamente, acesse a documentação completa
da API no link: https://pokeapi.co/. Todas as chamadas foram testadas e geradas via Postman.

A ideia é montar um sistema de coleta que busque todos os pokemons e depois as
particularidades de cada um deles. 

Primeiro passo: obtendo os pokémons disponíveis. Código gerado via Postman
necessário para obter a primeira consulta em Python:
'''

import requests

url = "https://pokeapi.co/api/v2/pokemon/"

payload = {}
headers = {}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)

'''
Você notará que, ao executar pokeAPI_pr_consulta.py no console (VSC ou Prompt de Comando),
A resposta será um JSON com os 20 primeiros registros de pokémon. O primeiro campo, count,
denota quantos dados daquele endpoint estão disponíveis. Para obter todos os registros, será
necessário criar uma estrutura em loop para varrer toda a paginação da API.
Abra poke_API_full_save.py, Arquivo 2, para continuar o fluxo de trabalho.
'''