'''
Esta é uma aplicação de portfólio. Arquivo 4.

Neste trabalho, a ideia será modificar a rotina fornecida pelo Postman no primeiro
contato com a API, varrendo todos os registros (página por página). Por padrão,
a PokeAPI é configurada com paginação de 20 elementos por vez. Depois, obter os dados
exclusivos de cada Pokémon. Neste caso, será utilizado page-save: cada arquivo JSON
será gerado individualmente conforme cada página - no caso, 20 registros.
'''

import requests
import json

url = "https://pokeapi.co/api/v2/pokemon/"
all_pokemons = list()
counter = 1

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

        all_pokemons.append(fields)
        print(response_pokemon["id"])

    '''
    A grande diferença entre este caso e o micro-save é que neste, o aninhamento da rotina
    de salvamento do dado ocorre dentro da estrutura while, não do for. De forma muito parecida
    com o esquema da URL, a variável counter será redefinida após cada loop, para que seja
    possível utilizá-la no salvamento dos arquivos JSON.
    '''

    file_path = rf"C:\Users\Gabriel Dias\Desktop\DataExtrationPokeAPI\results_page_save\page_{counter}.json"

    with open(file_path, "w") as outfile:
        print(f"Arquivo sendo salvo em: {file_path}")
        json.dump(all_pokemons, outfile)
    outfile.close()

    counter = counter + 1
    url = response["next"]

    '''
    Como o salvamento será por página, após a extração ocorrer completamente, a lista deve
    estar totalmente vazia para começar o próximo loop. Caso contrário, o segundo arquivo
    JSON terá todos os registros do primeiro, o terceiro todos os registros do segundo e assim
    por diante. Neste sentido, a variável all_pokemons deve também ser redefinida, de forma:
    '''

    all_pokemons = list()

    if url == "https://pokeapi.co/api/v2/pokemon/?offset=40&limit=20":
        break
