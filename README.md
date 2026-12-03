La Juste Conso contre l'IA
Un jeu en console : une voiture s'affiche (poids, puissance, cylindrée), toi et une IA devinez sa consommation aux 100 km. Le plus proche de la vraie valeur marque le point. L'IA a été entraînée sur 392 vraies voitures (jeu de données Auto MPG, converti en unités françaises).

Contenu du dépôt
| Fichier | Rôle |
|---|---|
| notebook.ipynb | Lundi à mercredi : exploration des données, IA faite à la main, IA avec scikit-learn |
| game.py | Jeudi : le jeu en console |
| cars.csv | Les 392 voitures (poids, puissance, cylindrée, consommation) |

Installation
Python 3 est nécessaire. Dans un terminal :

pip install pandas matplotlib scikit-learn


Lancer le jeu
Place cars.csv dans le même dossier que game.py, puis :

python game.py


Règles
5 manches, avec des voitures tirées au hasard parmi les voitures de test (que l'IA n'a jamais vues).
À chaque manche, tape ton estimation en L/100 km (la virgule est acceptée : 8,5). Une saisie invalide (lettres, nombre négatif ou nul) est redemandée.
Le plus proche de la vraie consommation gagne la manche.
À la fin, le jeu affiche l'erreur moyenne du joueur et celle de l'IA.

Exemple :

Manche 1 : Honda Civic CVCC (1978)
816 kg, 61 ch, 1491 cm3
Votre estimation (L/100 km) : 9,5
Vraie conso : 6.5 | Vous : 9.5 | IA : 6.5 -> gagnant : ai
Score : vous 0 - 1 IA


Les fonctions de game.py
train_ai(path) : lit le CSV, sépare entraînement (80 %) et test (20 %), entraîne le modèle et retourne (modele, test).
read_propositions(text) : convertit la saisie en nombre, ou retourne None si elle est invalide.
compare(proposition_player, proposition_ai, real_value) : retourne "player", "ai" ou "draw".
play_game(modele, test, nb_rounds=5) : déroule la partie (seule fonction qui affiche et demande une saisie).

Ce que j'ai compris d'une IA
Une IA, ici, est une formule (une droite) dont les nombres, appelés paramètres, sont trouvés à partir d'exemples : ce sont les 392 voitures.
« Apprendre », c'est trouver les paramètres qui font le moins d'erreurs ; je l'ai fait à la main, puis l'ordinateur a testé toutes les droites d'une grille, puis scikit-learn l'a fait en une ligne (fit).
On mesure l'IA sur des voitures jamais vues (le jeu de test), comme un examen dont les questions n'ont pas été vues en cours.
Une erreur n'est « bonne » que par comparaison : l'IA se trompe d'environ 1,2 L/100 km, contre environ 3 pour une « IA » qui prédirait toujours la moyenne.
Limites : les voitures datent de 1970 à 1982, donc l'IA ne sait rien des voitures d'aujourd'hui, et passer de 1 à 3 variables n'a presque pas amélioré l'erreur (poids, puissance et cylindrée vont dans le même sens).
﻿
 
 
 
 
 
 
