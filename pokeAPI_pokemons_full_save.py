'''
Esta é uma aplicação de portfólio. Arquivo 2.

Neste trabalho, a ideia será modificar a rotina fornecida pelo Postman no primeiro
contato com a API, varrendo todos os registros (página por página). Por padrão,
a PokeAPI é configurada com paginação de 20 elementos por vez. Depois, obter os dados
exclusivos de cada Pokémon. Então, registrar um JSON com todos os registros obtidos
durante o processo de varredura. Crie pastas dentro da aplicação para salvar resultados.
'''

import requests
import json

url = "https://pokeapi.co/api/v2/pokemon/"
all_pokemons = list()

'''
Para fazer a varredura, será necessário estabelecer uma estrutura de laço, capaz
de continuar obtendo os registros conforme houverem links de páginas posteriores nas
chamadas no endpoint de interesse da url original da PokeAPI.
Importante: A última página terá {..., "next": "null", ...} como chave/valor.
'''

while url != None:
    payload = {}
    headers = {}

    '''
    Mudando o .text de lugar para que a variável retorne os dados de uma só vez, diretamente. Também,
    transformando a variável response em um JSON, para facilitar a visualização/manipulação dos resultados
    da consulta. Os nomes dos pokémons estão no campo results.
    '''

    response = json.loads(requests.request("GET", url, headers=headers, data=payload).text)

    '''
    Arquivos JSON, por terem estrutura de lista, facilitam a criação de laços. Por exemplo, é
    possível estabelecer uma estrutura de laço para extrair as características excluisivas de
    cada pokemón na páginas respectiva da url atual. A estruturação da chamada é idêntica à 
    respectiva url dos nomes dos pokemóns. O endpoint para as características de cada pokémon
    seguem a estrutura: https://pokeapi.co/api/v2/pokemon/nome_do_pokemon.
    '''

    for item in response["results"]:
        pokemon_name = item["name"]
        url_pokemon = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
        response_pokemon = json.loads(requests.request("GET", url_pokemon, headers=headers, data=payload).text)

        '''
        Salvando apenas os objetos que interessam:
        '''
        
        fields = {
            "name": pokemon_name,
            "id": response_pokemon["id"],
            "height": response_pokemon["height"],
            "weight": response_pokemon["weight"],
            "deafult_form": response_pokemon["is_default"]
        }

        '''
        Criando uma lista com todos os pokemons que serão salvos. E um indicador simples de
        processamento contínuo ao rodar o script no console.
        '''

        all_pokemons.append(fields)
        print(response_pokemon["id"])

    '''
    Obtendo a url da próxima página na página atual. Isso mudará a variável url no ambiente global,
    causando o re-início sistemático do while (cumprindo o critério while url != None). Ele fará o
    mesmo processo de varredura toda vez, enquanto "next" não for "null" ou "none".
    '''
    
    url = response["next"]

    '''
    Limitando as requisições usando igualdade de campos. Existem n outras formas de fazer a mesma coisa.
    '''

    if url == "https://pokeapi.co/api/v2/pokemon/?offset=40&limit=20":
        break

'''
Resultado da lista com todos os pokémons no console:
'''

print(all_pokemons)

'''
Estruturando uma rotina usando a lista all_pokemons para salvar os dados de cada pokémon 
num arquivo JSON com todos os registros. O primeiro passo é indicar o caminho para salvar    
o arquivo. Recomendo manter dentro da aplicação, mas fica a critério do usuário. Lembre-se de 
substituir para sua realidade, obtendo o caminho completo do ponto onde você deseja salvar 
o arquivo JSON. O último ponto será resultado no processamento - o JSON de cada pokémon.
'''

file_path = r"C:\Users\Gabriel Dias\Desktop\DataExtrationPokeAPI\results_full_save\pokemon_list.json"

with open(file_path, "w") as outfile:
    print(f"Arquivo sendo salvo em: {file_path}")

    '''
    O método dump da biblioteca json serve para estruturar as respostas Python-Like em JSON-Like:
    '''

    json.dump(all_pokemons, outfile)

'''
Fechando a pasta que foi aberta para o acesso.
'''

outfile.close()

'''
Para avançar, abra o Arquivo 3 da aplicação, pokeAPI_pokemons_m_save.py
'''
