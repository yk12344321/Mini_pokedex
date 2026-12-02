# Mini Pokédex

Script Python qui affiche les informations de deux Pokémon (types, poids, taille, statistiques) et compare leur attaque. Les données viennent de l'API PokeAPI.

## Utilisation

```
python pokedex.py pikachu bulbasaur
```

Le premier argument est le premier Pokémon, le second est celui avec lequel on le compare. Les noms sont en anglais.

## Exemple de sortie

```

pikachu
electric
6.0 kg
0.4 m
hp : 35
attack : 55
defense : 40
special-attack : 50
special-defense : 50
speed : 90

bulbasaur
grass, poison
6.9 kg
0.7 m
hp : 45
attack : 49
defense : 49
special-attack : 65
special-defense : 65
speed : 45
pikachu a plus d'attaque que bulbasaur
```

## Fonctionnalités

- Types, poids (en kg), taille (en m) et statistiques de base
- Comparaison de l'attaque de deux Pokémon
- Gestion des erreurs : message clair si le Pokémon n'existe pas ou s'il n'y a pas de connexion Internet

## Prérequis

Python 3.8 ou plus récent et la bibliothèque `requests` :

```
python -m pip install requests
```

## Source des données

API [PokeAPI](https://pokeapi.co)