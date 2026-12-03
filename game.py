# ==============================================================================
# 1. LES IMPORTS ET LES CONSTANTES (données par le sujet)
# ==============================================================================
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Les 3 colonnes qui servent à deviner la consommation
VARIABLES = ["weight", "horsepower", "cylinders"]
# La colonne que l'on cherche à prédire (attention : 'conso_l100km' dans ton CSV)
TARGET = "conso_l100km"


# ==============================================================================
# 2. FONCTION 4.1 : ENTRAÎNER L'IA (train_ai)
# ==============================================================================
def train_ai(path="cars.csv"):
    """
    Lit le fichier CSV, sépare les données en entraînement (80%) et test (20%),
    entraîne l'IA sur l'entraînement et renvoie le modèle + le tableau de test.
    """
    # On lit le fichier des voitures
    cars = pd.read_csv(path)

    # X contient les 3 caractéristiques, y contient la vraie consommation
    X = cars[VARIABLES]
    y = cars[TARGET]

    # On sépare en 80% entraînement et 20% test (random_state=42 fixe le hasard)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # On crée et on entraîne le modèle (comme mercredi)
    modele = LinearRegression()
    modele.fit(X_train, y_train)

    # On récupère les voitures complètes du jeu de test (avec leur nom et leur année)
    test = cars.loc[X_test.index]

    # On renvoie les deux résultats sous forme de tuple
    return modele, test


# ==============================================================================
# 3. FONCTION 4.2 : VÉRIFIER LA SAISIE DU JOUEUR (read_propositions)
# ==============================================================================
def read_propositions(text):
    """
    Transforme le texte tapé par le joueur en nombre décimal (float).
    Accepte la virgule (ex: "8,5" -> 8.5).
    Renvoie None si ce n'est pas un nombre ou s'il est négatif ou égal à 0.
    """
    # On remplace une éventuelle virgule française par un point
    text_clean = text.replace(",", ".")

    # try / except permet d'éviter que le programme plante si le joueur tape "abc"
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
# ==============================================================================
def compare(proposition_player, proposition_ai, real_value):
    """
    Compare l'écart du joueur et l'écart de l'IA par rapport à la vraie valeur.
    Celui qui a le plus petit écart gagne la manche.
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
# ==============================================================================
def play_game(modele, test, nb_rounds=5):
    """
    Lance une partie de 5 manches contre l'IA et affiche les scores et erreurs.
    """
    # Étape 1 : On tire 5 voitures au hasard parmi celles que l'IA n'a jamais vues
    cars_game = test.sample(nb_rounds)

    # On initialise les compteurs de points et les listes d'erreurs
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    # Étape 2 : On parcourt les 5 voitures une par une
    # enumerate(..., start=1) permet d'avoir le numéro de manche (1, 2, 3, 4, 5)
    for manche, (_, car) in enumerate(cars_game.iterrows(), start=1):
        # Étape 3 : On affiche les infos de la voiture
        print(f"\nManche {manche} : {car['name']} ({car['year']})")
        print(f"{car['weight']} kg, {car['horsepower']} ch, {car['cylinders']} cm3")

        # On redemande en boucle tant que read_propositions renvoie None
        proposition_player = None
        while proposition_player is None:
            saisie = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(saisie)
            if proposition_player is None:
                print("Entrée invalide. Entrez un nombre positif (ex: 8.5).")

        # Étape 4 : L'IA fait sa prédiction (comme dans le sujet page 16)
        proposition_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real_value = car[TARGET]

        # Étape 5 : On compare, on met à jour le score et on garde les erreurs
        gagnant = compare(proposition_player, proposition_ai, real_value)
        if gagnant == "player":
            score_player = score_player + 1
        elif gagnant == "ai":
            score_ai = score_ai + 1

        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        # Affichage du résultat de la manche
        print(
            f"Vraie conso : {real_value:.1f} | Vous : {proposition_player:.1f} | IA : {proposition_ai:.1f} -> gagnant : {gagnant}"
        )
        print(f"Score : vous {score_player} - {score_ai} IA")

    # Étape 6 : Fin de partie, calcul des erreurs moyennes (somme / longueur)
    moyenne_player = sum(errors_player) / len(errors_player)
    moyenne_ai = sum(errors_ai) / len(errors_ai)

    print("\nPartie terminée !")
    print(f"Votre erreur moyenne : {moyenne_player:.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {moyenne_ai:.2f} L/100 km")


# ==============================================================================
# 6. LANCEMENT DU PROGRAMME (donné par le sujet)
# ==============================================================================
if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)