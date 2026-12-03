# ==============================================================================
# 1. LES IMPORTS ET LES CONSTANTES (données par le sujet)
# ==============================================================================
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Les 3 colonnes qui servent à deviner la consommation
VARIABLES = ["weight", "horsepower", "cylinders"]
# La colonne que l'on cherche à prédire (dans ton CSV, elle s'appelle 'conso_l100km')
TARGET = "conso_l100km"


# ==============================================================================
# 2. FONCTION 4.1 : ENTRAÎNER L'IA (train_ai)
# Règle : aucun print() ni input() dans cette fonction.
# ==============================================================================
def train_ai(path="cars.csv"):
    """
    Lit le fichier CSV, sépare les données en entraînement (80%) et test (20%),
    entraîne l'IA sur l'entraînement et renvoie le modèle + le tableau de test.
    """
    # Étape 1 : On ouvre le fichier CSV avec pandas
    cars = pd.read_csv(path)

    # Étape 2 : On sépare les caractéristiques (X) et la consommation à prédire (y)
    X = cars[VARIABLES]
    y = cars[TARGET]

    # Étape 3 : On découpe en 80% entraînement et 20% test (random_state=42 fixe le hasard)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Étape 4 : On crée l'IA (régression linéaire) et on l'entraîne sur X_train et y_train
    modele = LinearRegression()
    modele.fit(X_train, y_train)

    # Étape 5 : On récupère les voitures complètes de test (avec leur nom et année)
    test = cars.loc[X_test.index]

    # On renvoie le modèle entraîné et le tableau des voitures de test
    return modele, test


# ==============================================================================
# 3. FONCTION 4.2 : VÉRIFIER LA SAISIE DU JOUEUR (read_propositions)
# Règle : aucun print() ni input() dans cette fonction.
# ==============================================================================
def read_propositions(text):
    """
    Transforme le texte tapé par le joueur en nombre décimal (float).
    Accepte la virgule française (ex: "8,5" -> 8.5).
    Renvoie None si ce n'est pas un nombre ou s'il est négatif ou égal à 0.
    """
    # On remplace une éventuelle virgule par un point pour que Python comprenne
    text_clean = text.replace(",", ".")

    # try / except permet d'attraper l'erreur si le joueur tape des lettres (ex: "abc")
    try:
        nombre = float(text_clean)
    except ValueError:
        return None

    # On vérifie que la consommation proposée est strictement supérieure à 0
    if nombre > 0:
        return nombre
    else:
        return None


# ==============================================================================
# 4. FONCTION 4.3 : DÉSIGNER LE GAGNANT DE LA MANCHE (compare)
# Règle : aucun print() ni input() dans cette fonction.
# ==============================================================================
def compare(proposition_player, proposition_ai, real_value):
    """
    Calcule l'écart de chacun avec la vraie consommation.
    Celui qui a le plus petit écart gagne la manche ("player", "ai" ou "draw").
    """
    # abs() donne toujours un écart positif (ex: abs(10 - 11.5) = 1.5)
    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)

    if ecart_player < ecart_ai:
        return "player"
    elif ecart_ai < ecart_player:
        return "ai"
    else:
        return "draw"


# ==============================================================================
# 5. FONCTION 4.4 : JOUER LA PARTIE EN CONSOLE (play_game)
# C'est la seule fonction qui affiche du texte (print) et pose des questions (input).
# ==============================================================================
def play_game(modele, test, nb_rounds=5):
    """
    Lance une partie complète de 5 manches contre l'IA et affiche le bilan final.
    """
    # Étape 1 : On tire 5 voitures au hasard parmi les voitures de test
    cars_game = test.sample(nb_rounds)

    # On prépare les compteurs de points et les listes pour stocker les erreurs
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    print("\n" + "=" * 50)
    print("BIENVENUE DANS LA JUSTE CONSO CONTRE L'IA")
    print("=" * 50)

    # Étape 2 : On parcourt les 5 voitures une par une
    # enumerate(..., start=1) donne le numéro de la manche (1, 2, 3, 4, 5)
    for manche, (_, car) in enumerate(cars_game.iterrows(), start=1):
        # Étape 3 : On affiche les caractéristiques de la voiture
        print(f"\n--- MANCHE {manche} / {nb_rounds} ---")
        print(f"Modele    : {car['name'].title()} ({car['year']})")
        print(f"Poids     : {car['weight']} kg")
        print(f"Puissance : {car['horsepower']} ch")
        print(f"Cylindree : {car['cylinders']} cm3")
        print("-" * 30)

        # On redemande en boucle tant que read_propositions renvoie None
        proposition_player = None
        while proposition_player is None:
            saisie = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(saisie)
            if proposition_player is None:
                print("Entree invalide. Tapez un nombre positif (ex: 8.5).")

        # Étape 4 : L'IA fait sa prédiction à partir des 3 variables de la voiture
        proposition_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real_value = car[TARGET]

        # Étape 5 : On compare les propositions, on met à jour les scores et les erreurs
        gagnant = compare(proposition_player, proposition_ai, real_value)
        if gagnant == "player":
            score_player = score_player + 1
            texte_gagnant = "Vous gagnez cette manche !"
        elif gagnant == "ai":
            score_ai = score_ai + 1
            texte_gagnant = "L'IA gagne cette manche !"
        else:
            texte_gagnant = "Egalite parfaite !"

        # On ajoute les écarts absolus de cette manche dans les deux listes
        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(prop_ai - real_value) if False else abs(proposition_ai - real_value))

        # On affiche le bilan de la manche (:.1f arrondit à 1 chiffre après la virgule)
        print(f"\nRESULTATS DE LA MANCHE {manche} :")
        print(f"  - Vraie conso : {real_value:.1f} L/100 km")
        print(f"  - Votre choix : {proposition_player:.1f} L/100 km")
        print(f"  - Choix IA    : {proposition_ai:.1f} L/100 km")
        print(f"  -> {texte_gagnant}")
        print(f"\nSCORE : Vous {score_player} - {score_ai} IA")

    # Étape 6 : Fin de partie, calcul des erreurs moyennes (somme / longueur)
    moyenne_player = sum(errors_player) / len(errors_player)
    moyenne_ai = sum(errors_ai) / len(errors_ai)

    print("\n" + "=" * 50)
    print("PARTIE TERMINEE !")
    print("=" * 50)
    print(f"Score final            : Vous {score_player} - {score_ai} IA")
    print(f"Votre erreur moyenne   : {moyenne_player:.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {moyenne_ai:.2f} L/100 km")
    print("=" * 50 + "\n")


# ==============================================================================
# 6. LANCEMENT DU PROGRAMME (donné par le sujet)
# ==============================================================================
if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)