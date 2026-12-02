import requests
import argparse

def recuperer_pok(nom):
    url= f"https://pokeapi.co/api/v2/pokemon/{nom}"
    try:
        reponse=requests.get(url)
    except requests.exceptions.ConnectionError:
        print("Pour fonctionner le pokedex a besoin d'internet")
        exit()
    if reponse.status_code!=200:
        print("pokemon introuvable")
        exit()
    donnee=reponse.json()
    poids=donnee["weight"]/10
    taille=donnee["height"]/10
    nme=donnee["name"]
    types=[]
    for k in donnee["types"]:
        types.append(k['type']['name'])
    stats = { }

    for k in donnee["stats"]:
        stats[k["stat"]["name"]]=k["base_stat"]
    return stats,nme,types,poids,taille


def affichage(stats,nme,types,poids,taille):
    print( )
    print(nme)
    print(", ".join(types))
    print(poids,"kg")
    print(taille,"m")
    for nom_stats ,valeur in stats.items():
        print(f"{nom_stats} : {valeur}")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="donner des infos sur des pokemons")
    parser.add_argument("name",type=str ,help="nom du pokemon")
    parser.add_argument("poke",type=str ,help="nom du pokemon a comparer avec ")
    args = parser.parse_args()
    stats,nme,types,poids,taille =recuperer_pok(args.name)
    stats2,nme2,types2,poids2,taille2=recuperer_pok(args.poke)
    affichage(stats,nme,types,poids,taille)
    affichage(stats2,nme2,types2,poids2,taille2)
    if stats["attack"]<stats2["attack"]:
        print(f"{nme2} a plus d'attaque que {nme}")

    elif stats["attack"]>stats2["attack"]:
        print(f"{nme} a plus d'attaque que {nme2}")
        
    else:
        print(f"{nme2} a autant d'attaque que {nme}")
