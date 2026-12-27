"""
Script d'authentification automatisée de billets de banque.
Projet 12 - Détection de faux billets (ONCFM).

Modes d'appel en ligne de commande :
  1. Mode lot (CSV) :
     python detection_billets.py chemin_vers_fichier.csv

  2. Mode unitaire (6 mesures géométriques) :
     python detection_billets.py <diagonal> <height_left> <height_right> <margin_low> <margin_up> <length>
"""

import sys
import os
import pandas as pd
import joblib

# Liste ordonnée des 6 descripteurs morphologiques requis
FEATURES = [
    'diagonal',
    'height_left',
    'height_right',
    'margin_low',
    'margin_up',
    'length'
]

FICHIER_MODELE = "modele_logreg.joblib"
FICHIER_SCALER = "scaler.joblib"


def trouver_fichier(nom_fichier):
    """Recherche un fichier dans le répertoire courant ou parent."""
    chemins_possibles = [
        nom_fichier,
        os.path.join("..", nom_fichier),
        os.path.join(".", nom_fichier)
    ]
    for chemin in chemins_possibles:
        if os.path.isfile(chemin):
            return chemin
    return None


def charger_artefacts():
    """Charge le modèle et le scaler sérialisés (.joblib)."""
    chemin_mod = trouver_fichier(FICHIER_MODELE)
    chemin_sc = trouver_fichier(FICHIER_SCALER)

    if not chemin_mod or not chemin_sc:
        print(f"Erreur : '{FICHIER_MODELE}' ou '{FICHIER_SCALER}' introuvable.", file=sys.stderr)
        sys.exit(1)

    modele = joblib.load(chemin_mod)
    scaler = joblib.load(chemin_sc)
    return modele, scaler


def predire_lot_csv(chemin_csv, modele, scaler):
    """Effectue l'inférence sur un fichier CSV et restitue un tableau clair et aligné."""
    if not os.path.isfile(chemin_csv):
        print(f"Erreur : Fichier CSV introuvable à l'emplacement '{chemin_csv}'.", file=sys.stderr)
        sys.exit(1)

    df = pd.read_csv(chemin_csv)

    colonnes_manquantes = [f for f in FEATURES if f not in df.columns]
    if colonnes_manquantes:
        print(f"Erreur : Le fichier CSV ne contient pas les variables attendues : {colonnes_manquantes}", file=sys.stderr)
        sys.exit(1)

    # Standardisation
    X_scaled = pd.DataFrame(scaler.transform(df[FEATURES]), columns=FEATURES)

    # Inférence et probabilités
    predictions = modele.predict(X_scaled)
    probabilites = modele.predict_proba(X_scaled)[:, 1]

    # Construction du tableau de résultats
    resultats = []
    ids = df['id'] if 'id' in df.columns else [f"Billet_{i+1}" for i in range(len(df))]

    for identifiant, verdict, proba in zip(ids, predictions, probabilites):
        statut = "Authentique (Vrai)" if verdict else "Contrefacon (Faux)"
        resultats.append({
            "ID": identifiant,
            "Résultat": statut,
            "Probabilité d'authenticité": f"{proba * 100:.2f} %" if proba >= 0.01 else f"{proba * 100:.3f} %"
        })

    df_tableau = pd.DataFrame(resultats)

    # Affichage formaté
    print("\n" + "=" * 58)
    print("         TABLEAU D'EXPERTISE DES BILLETS")
    print("=" * 58)
    print(df_tableau.to_string(index=False))
    print("=" * 58)

    nb_vrais = sum(predictions)
    nb_faux = len(predictions) - nb_vrais
    print(f"Bilan : {nb_vrais} authentique(s) | {nb_faux} contrefaçon(s)\n")


def predire_billet_unitaire(mesures, modele, scaler):
    """Effectue l'inférence pour un billet unique avec une restitution claire."""
    try:
        valeurs_numeriques = [float(v) for v in mesures]
    except ValueError:
        print("Erreur : Les 6 mesures géométriques doivent être des valeurs numériques.", file=sys.stderr)
        sys.exit(1)

    df_unitaire = pd.DataFrame([valeurs_numeriques], columns=FEATURES)
    X_scaled = pd.DataFrame(scaler.transform(df_unitaire[FEATURES]), columns=FEATURES)

    prediction = bool(modele.predict(X_scaled)[0])
    proba = modele.predict_proba(X_scaled)[:, 1][0]

    statut = "Authentique (Vrai)" if prediction else "Contrefacon (Faux)"
    proba_str = f"{proba * 100:.2f} %" if proba >= 0.01 else f"{proba * 100:.3f} %"

    print("\n" + "=" * 48)
    print("         RÉSULTAT DE L'EXPERTISE UNITAIRE")
    print("=" * 48)
    print(f"  Résultat                    : {statut}")
    print(f"  Probabilité d'authenticité  : {proba_str}")
    print("=" * 48 + "\n")


if __name__ == "__main__":
    args = sys.argv[1:]

    if len(args) == 1:
        modele, scaler = charger_artefacts()
        predire_lot_csv(args[0], modele, scaler)

    elif len(args) == 6:
        modele, scaler = charger_artefacts()
        predire_billet_unitaire(args, modele, scaler)

    else:
        print("Syntaxe incorrecte.", file=sys.stderr)
        print("Usage attendu :", file=sys.stderr)
        print("  1. Fichier CSV : python detection_billets.py <chemin_fichier.csv>", file=sys.stderr)
        print("  2. Billet unique : python detection_billets.py <diag> <h_left> <h_right> <m_low> <m_up> <length>", file=sys.stderr)
        sys.exit(1)
