
# Projet 12 – Détection automatique de faux billets

**Formation Data Analyst | OpenClassrooms | Octobre 2026**

---

## Sommaire

1. [Contexte et besoins métiers](#1-contexte-et-besoins-métiers)
2. [Données et périmètre](#2-données-et-périmètre)
3. [Démarche et méthodologie](#3-démarche-et-méthodologie)
4. [Outils et technologies](#4-outils-et-technologies)
5. [Résultats obtenus](#5-résultats-obtenus)
6. [Impact métier et recommandations](#6-impact-métier-et-recommandations)
7. [Limites et perspectives](#7-limites-et-perspectives)
8. [Compétences mobilisées](#8-compétences-mobilisées)
9. [Livrables et preuves associées](#9-livrables-et-preuves-associées)

---

## 1. Contexte et besoins métiers

Dans le cadre d'une mise en situation professionnelle pour l'Organisation nationale de lutte contre le faux monnayage (ONCFM), ce projet vise à développer une solution automatisée permettant de distinguer les billets authentiques des contrefaçons à partir de leurs caractéristiques géométriques.

Les principaux besoins métiers sont les suivants :

- Automatiser la détection des faux billets.
- Fiabiliser le processus d'authentification.
- Minimiser le risque d'accepter un billet contrefait.
- Comparer plusieurs algorithmes de Machine Learning afin de sélectionner le modèle le plus adapté.
- Développer une application permettant de classifier de nouveaux billets.

## 2. Données et périmètre

Les données fournies dans le cadre du projet portent sur les caractéristiques géométriques de billets numérisés.

| Indicateur | Valeur |
|---|---:|
| Nombre total de billets | 1 500 |
| Billets authentiques | 1 000 |
| Faux billets | 500 |
| Variables explicatives | 6 |
| Variable cible | is_genuine |
| Doublons | 0 |
| Valeurs manquantes | 37 |

Les six variables explicatives correspondent à la longueur, à la diagonale, aux hauteurs gauche et droite ainsi qu'aux marges supérieure et inférieure des billets, exprimées en millimètres.

Les valeurs manquantes concernent exclusivement la marge inférieure (`margin_low`).

## 3. Démarche et méthodologie

La démarche analytique s'articule autour des étapes suivantes :

1. **Audit et exploration des données :** contrôle de la qualité, analyse descriptive, étude des distributions et des corrélations.
2. **Préparation des données :** traitement des 37 valeurs manquantes par régression linéaire multiple et contrôle de la complétude.
3. **Analyse multidimensionnelle :** standardisation des variables et analyse en composantes principales (ACP).
4. **Modélisation :** comparaison de quatre algorithmes d'apprentissage supervisé et non supervisé.
5. **Évaluation des performances :** analyse des matrices de confusion, de l'exactitude globale et des erreurs de classification.
6. **Sélection du modèle :** prise en compte des performances, de l'explicabilité et des risques métiers.
7. **Développement de l'application :** création d'un script Python permettant de classifier de nouveaux billets.

La modélisation repose sur une répartition de 80 % des observations pour l'entraînement et de 20 % pour le test.

## 4. Outils et technologies

| Outils et méthodes | Utilisation |
|---|---|
| Python | Analyse, modélisation et développement |
| Jupyter Notebook | Exploration et documentation de la démarche |
| Pandas | Manipulation et préparation des données |
| Régression linéaire multiple (OLS) | Traitement des valeurs manquantes |
| ACP | Analyse multidimensionnelle |
| Scikit-learn | Entraînement et évaluation des modèles |
| K-Means | Apprentissage non supervisé |
| Régression logistique | Classification supervisée |
| K-Nearest Neighbors (K-NN) | Classification supervisée |
| Random Forest | Classification supervisée |
| Joblib | Sauvegarde et chargement du modèle et du scaler |
| PowerPoint | Restitution des résultats |

## 5. Résultats obtenus

### Analyse exploratoire et préparation des données

- Traitement des 37 valeurs manquantes.
- Obtention d'un jeu de données complet de 1 500 observations.
- Identification de la longueur et des marges parmi les caractéristiques les plus discriminantes.
- Mise en évidence de la séparation des catégories de billets grâce à l'ACP.

### Comparaison des modèles

Les performances suivantes ont été obtenues sur un jeu de test de 300 billets.

| Modèle | Exactitude | Erreurs de classification | Faux billets non détectés |
|---|---:|---:|---:|
| K-Means | 98,67 % | 4 | 2 |
| Régression logistique | 99,33 % | 2 | 1 |
| K-NN | 99,00 % | 3 | 2 |
| Random Forest | 99,00 % | 3 | 2 |

### Modèle retenu : régression logistique

La régression logistique a été sélectionnée pour ses performances, sa simplicité d'intégration et son explicabilité.

Sur les 300 billets du jeu de test :

- 298 billets correctement classés.
- 99 faux billets détectés sur 100.
- 199 billets authentiques correctement identifiés sur 200.

### Application de détection

Un script Python a été développé pour permettre deux modes d'utilisation :

- Analyse d'un ensemble de billets à partir d'un fichier CSV.
- Analyse individuelle d'un billet à partir de ses six mesures géométriques.

L'application restitue le résultat de la classification ainsi que la probabilité d'authenticité associée.

## 6. Impact métier et recommandations

La solution développée présente plusieurs bénéfices potentiels :

- Automatisation du processus de classification.
- Réduction du risque d'accepter des billets contrefaits.
- Harmonisation des contrôles.
- Facilitation de l'intégration du modèle dans un processus opérationnel.
- Amélioration de l'aide à la décision grâce aux probabilités d'authenticité.

Il est recommandé de maintenir un contrôle complémentaire pour les situations incertaines, de surveiller régulièrement les performances du modèle et d'étudier l'ajustement du seuil de décision en fonction du coût métier des erreurs.

## 7. Limites et perspectives

### Limites

- Volumétrie limitée à 1 500 observations.
- Analyse fondée uniquement sur des caractéristiques géométriques.
- Déséquilibre entre les deux classes.
- Risque résiduel de mauvaise classification.
- Sensibilité de l'application à la conformité du format et des colonnes du fichier CSV.
- Absence de mesure des bénéfices en conditions réelles de production.

### Perspectives d'amélioration

- Élargir le jeu de données à de nouveaux échantillons.
- Renforcer la validation du modèle sur des données indépendantes.
- Vérifier la robustesse des étapes de prétraitement et d'imputation.
- Optimiser le seuil de classification selon les risques métiers.
- Renforcer les contrôles à l'importation des fichiers.
- Développer une interface accessible aux utilisateurs non techniques.

## 8. Compétences mobilisées

| Domaine | Compétences |
|---|---|
| Analyse métier | Identification des besoins et des risques opérationnels |
| Qualité des données | Audit, contrôle et traitement des valeurs manquantes |
| Analyse statistique | Régression linéaire, corrélations et ACP |
| Machine Learning supervisé | Entraîner un modèle d'apprentissage supervisé pour réaliser une prédiction |
| Machine Learning non supervisé | Entraîner et exploiter un modèle d'apprentissage non supervisé |
| Évaluation des modèles | Comparer les performances et analyser les erreurs |
| Développement Python | Concevoir une application automatisée de classification |
| Communication | Restituer les résultats et justifier les choix techniques et métiers |

[Consulter le référentiel général des compétences et preuves associées](https://github.com/imane-hmd/imane-hmd/blob/main/README.md#compétences-et-preuves-associées)

## 9. Livrables et preuves associées

### Livrables principaux

| Livrable | Description | Accès |
|---|---|---|
| Notebook d'analyse | Préparation des données, analyses statistiques, modélisation et comparaison des performances | [Consulter le notebook](./Livrables/01-Analyse/Hamidouche_Imane_1_Notebook_analyse_102026.ipynb) |
| Notebook d'application | Application du modèle de classification | [Consulter le notebook](./Livrables/02-Application/Hamidouche_Imane_2_script_application_102026.ipynb) |
| Présentation | Synthèse de la démarche, des résultats et du choix du modèle | [Télécharger la présentation](./Livrables/Hamidouche_Imane_3_presentation_102026.pptx) |

### Fichiers complémentaires

| Fichier | Description | Accès |
|---|---|---|
| Script Python | Détection automatique de faux billets | [Consulter le code source](./Livrables/02-Application/detection_billets.py) |
| Modèle entraîné | Modèle de régression logistique sérialisé | [Télécharger le modèle](./Livrables/02-Application/modele_logreg.joblib) |
| Scaler | Standardisation des variables explicatives | [Télécharger le scaler](./Livrables/02-Application/scaler.joblib) |

---

**[Retour au portfolio professionnel](https://github.com/imane-hmd)**
