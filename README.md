# ue19-lab-05
HEAD

Application Python qui interroge un service d'API public pour afficher une phrase de Chuck Norris.

## Service d'API public utilisé

Nom: Chuck Norris API

URL: https://api.chucknorris.io/jokes/random

Réponse : .json (avec champ : value)

## Foncionnalités

Interroge (GET) un serveur d'API public, enregistre la réponse, la lit et affiche la phrase de Chuck Norris, indique si une erreur s'est passée lors du procédé.

## Prérequis

Python 3

## Installation et lancement

pip install -r requirements.txt

python app.py

## Structure du projet

app.py : le programme python qui interroge le service d'API public

Dockerfile : fichier qui permet de créer l'image du conteneur, qui doit exécuter app.py.

requirements.txt : Les prérequis à installer pour faire démarrer app.py

README.md : description des fonctionnalités du programme

Labo Séc op 5
 1397fd784f1e61650dafab6cccceb6acfb39919e
