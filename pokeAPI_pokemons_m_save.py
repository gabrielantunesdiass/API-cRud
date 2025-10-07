'''
Esta é uma aplicação de portfólio. Arquivo 3.

Neste trabalho, a ideia será modificar a rotina fornecida pelo Postman no primeiro
contato com a API, varrendo todos os registros (página por página). Por padrão,
a PokeAPI é configurada com paginação de 20 elementos por vez. Depois, obter os dados
exclusivos de cada Pokémon. Neste caso, será utilizado micro-save: cada pokemón será 
salvo num arquivo JSON individual, criando vários arquivos neste caso.
'''

import requests
import json

url = "https://pokeapi.co/api/v2/pokemon/"

while url != None:
    payload = {}
    headers = {}

    response = json.loads(requests.request("GET", url, headers=headers, data=payload).text)

    for item in response["results"]:
        pokemon_name = item["name"]
        url_pokemon = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
        response_pokemon = json.loads(requests.request("GET", url_pokemon, headers=headers, data=payload).text)
        
        fields = {
            "name": pokemon_name,
            "id": response_pokemon["id"],
            "height": response_pokemon["height"],
            "weight": response_pokemon["weight"],
            "deafult_form": response_pokemon["is_default"]
        }

        print(response_pokemon["id"])

        '''
        Estruturando uma rotina usando o dicionário fields para salvar os dados de cada pokémon 
        num arquivo JSON individual. Como a ideia é um JSON por pokémon, a rotina de salvamento
        pode ficar dentro do for (que faz a coleta de cada registro individual). A diferença para
        o full-save é que neste caso, será utilizado o dicionario fields diretamente, e a estrutura
        de salvamento não fica mais apenas no fim de todo o processamento da coleta.
        '''

        file_path = rf"C:\Users\Gabriel Dias\Desktop\DataExtrationPokeAPI\results_m_save\{pokemon_name}.json"

        with open(file_path, "w") as outfile:
            print(f"Arquivo sendo salvo em: {file_path}")
            json.dump(fields, outfile)
        outfile.close()
    
    url = response["next"]

    if url == "https://pokeapi.co/api/v2/pokemon/?offset=40&limit=20":
        break
