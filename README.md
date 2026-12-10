# CRM Sales Opportunities Analysis

## Présentation du projet

Projet réalisé dans le cadre du cours Python for Data Science
du Master 1 AIDA (Intelligence Artificielle et Aide à la Décision)
à l'Université Paris Dauphine - PSL, Campus de Tunis,
année universitaire 2026-2027.

Ce projet vise à analyser les opportunités commerciales B2B
d'une entreprise fictive spécialisée dans la vente de matériel
informatique, afin de mieux comprendre les performances des
ventes, les taux de réussite et les cycles commerciaux.

En complément de l'analyse descriptive, une partie bonus
d'analyse prédictive explore la possibilité de prédire
le résultat d'une opportunité commerciale à l'aide de
modèles de classification supervisée.

## Équipe

- Mariem Mallek
- Sarra Zekri

## Problématique

Quels facteurs liés aux équipes commerciales, aux produits,
aux caractéristiques des clients et aux cycles de vente
sont associés à la performance commerciale et à la réussite
des opportunités de vente B2B ?

### Problématique prédictive complémentaire

Peut-on prédire si une opportunité commerciale sera gagnée
ou perdue à partir des informations disponibles avant
sa clôture ?

## Objectifs du projet

- Évaluer les performances des régions, des managers et
  des commerciaux.
- Analyser la contribution des produits et des gammes
  au chiffre d'affaires.
- Étudier les performances selon les caractéristiques
  des entreprises clientes.
- Analyser la relation entre la durée des cycles de vente,
  le taux de réussite et le montant des ventes.
- Identifier des pistes d'amélioration et formuler des
  recommandations commerciales.
- Évaluer le pouvoir prédictif des variables disponibles
  à l'aide de modèles de classification supervisée.

## Source des données

- **Dataset :** CRM Sales Opportunities
- **Source :** Maven Analytics - Data Playground
- **Source originale :** data.world
- **Lien :** https://mavenanalytics.io/data-playground/crm-sales-opportunities
- **Licence :** Public Domain (domaine public)
- **Version :** version publique non numérotée, utilisée
  dans le cadre du projet en novembre 2026.
- **Format :** CSV
- **Nombre d'opportunités :** 8 800
- **Période des clôtures :** mars à décembre 2017


### Fichiers de données

| Fichier | Description |
|---|---|
| accounts.csv | Informations sur les entreprises clientes |
| products.csv | Produits, gammes et prix catalogue |
| sales_teams.csv | Commerciaux, managers et régions |
| sales_pipeline.csv | Opportunités commerciales et statuts |
| data_dictionary.csv | Description des variables |

## Méthodologie

Le projet est organisé en huit phases :

1. **Introduction :** présentation du contexte, de la
   problématique et des questions de recherche.

2. **Compréhension des données :** exploration des fichiers,
   identification des variables et compréhension des
   relations entre les tables.

3. **Qualité et nettoyage des données :** traitement des
   valeurs manquantes, des doublons, des incohérences,
   des valeurs atypiques et des types de données.

4. **Transformation des données :** jointure des tables,
   création de variables dérivées et construction d'une
   table analytique enrichie.

5. **Analyse des données :** calcul des indicateurs de
   performance et analyse des équipes commerciales,
   des produits, des clients et des cycles de vente.

6. **Visualisation des données :** production de 13
   graphiques permettant de représenter et d'interpréter
   les principaux résultats de l'analyse descriptive.

7. **Conclusion générale :** synthèse des résultats,
   recommandations commerciales, limites et perspectives.

8. **Analyse prédictive (Bonus) :** application des méthodes
   de classification supervisée étudiées lors de la
   séance 12, comparaison des performances des modèles,
   prévention du Data Leakage et étude du phénomène
   de surapprentissage (Overfitting).

Des contrôles de validation sont intégrés tout au long
du notebook afin de vérifier la cohérence des traitements
et des résultats.

## Technologies utilisées

- Python 3.13.12
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Pillow
- Scikit-learn 1.10.0
- Jupyter Notebook
- IPython Kernel
- Git et GitHub

Les versions des dépendances Python sont définies dans
le fichier `requirements.txt`.

## Installation et configuration

### 1. Cloner le dépôt GitHub

```bash
git clone https://github.com/Mariem-Mallek/crm-sales-opportunities-analysis.git
cd crm-sales-opportunities-analysis
```

### 2. Créer l'environnement virtuel

```powershell
py -3.13 -m venv .venv
```

### 3. Activer l'environnement virtuel

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Installer les dépendances

```powershell
python -m pip install -r requirements.txt
```

### 5. Configurer le kernel Jupyter

```powershell
python -m ipykernel install --user --name crm --display-name "Python (CRM)"
```

### 6. Exécuter le projet

Ouvrir le fichier `project.ipynb` dans Visual Studio Code
ou Jupyter Notebook.

Sélectionner le kernel `Python (CRM)`, puis redémarrer
le kernel et exécuter toutes les cellules dans l'ordre
(Run All).

Les données nettoyées, la table analytique enrichie,
les figures et les résultats des modèles de classification
sont générés lors de l'exécution du notebook.

## Structure du projet

```text
crm-sales-opportunities-analysis/
│
├── data/
│   ├── raw/
│   │   ├── accounts.csv
│   │   ├── products.csv
│   │   ├── sales_teams.csv
│   │   ├── sales_pipeline.csv
│   │   └── data_dictionary.csv
│   │
│   └── processed/
│       ├── cleaned/
│       │   ├── accounts_clean.csv
│       │   ├── products_clean.csv
│       │   ├── sales_teams_clean.csv
│       │   └── sales_pipeline_clean.csv
│       │
│       └── enriched/
│           └── sales_analysis.csv
│
├── figures/
│
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── transformation.py
│   ├── analysis.py
│   ├── visualization.py
│   ├── validation.py
│   └── model.py
│
├── project.ipynb
├── checks.py
├── selfcheck_project.py
├── requirements.txt
├── README.md
├── .gitignore
└── .python-version
```

### Description des modules Python

| Module | Rôle |
|---|---|
| cleaning.py | Nettoyage et contrôle de la qualité des données |
| transformation.py | Jointures et création des variables dérivées |
| analysis.py | Calcul des indicateurs et analyses commerciales |
| visualization.py | Création et sauvegarde des figures |
| validation.py | Contrôle de l'intégrité et de la cohérence des données |
| model.py | Préparation des données, entraînement et évaluation des modèles de classification supervisée |

### Module d'analyse prédictive

Le module `src/model.py` contient deux fonctions principales :

- `prepare()` : préparation des données pour la classification
  et traitement des valeurs manquantes sans modification
  de la table originale.

- `evaluate()` : encodage des variables catégorielles,
  séparation des données en entraînement et test,
  entraînement d'une copie du modèle et calcul des
  scores Train Accuracy, Test Accuracy et Baseline.

Le module `src/visualization.py` contient également la
fonction `plot_tree_depth_performance()`, permettant
de visualiser l'évolution des performances d'entraînement
et de test selon la profondeur maximale de l'arbre
de décision.

## Principaux résultats

### Analyse descriptive

| Indicateur | Valeur |
|---|---:|
| Nombre total d'opportunités | 8 800 |
| Opportunités clôturées | 6 711 |
| Opportunités ouvertes | 2 089 |
| Ventes gagnées | 4 238 |
| Ventes perdues | 2 473 |
| Taux de réussite | 63,15 % |
| Chiffre d'affaires réalisé | 10 005 534 |
| Valeur moyenne d'une vente gagnée | 2 360,91 |
| Durée moyenne d'un cycle clôturé | 47,99 jours |

Le taux de réussite est calculé uniquement sur les
opportunités clôturées.

### Analyse prédictive (Bonus)

Cette analyse complémentaire repose sur les méthodes
de Machine Learning supervisé étudiées lors de la
séance 12 du cours Python for Data Science.

Elle utilise les 6 711 opportunités clôturées et
10 variables explicatives relatives aux équipes
commerciales, aux produits et aux entreprises clientes.

La variable `is_won` constitue la variable cible :

- 1 : opportunité gagnée.
- 0 : opportunité perdue.

Les données sont séparées en deux ensembles :

- **Training Set :** 75 %, soit 5 033 opportunités.
- **Test Set :** 25 %, soit 1 678 opportunités.

La séparation est stratifiée et reproductible grâce
aux paramètres `stratify=y` et `random_state=42`.

Les variables susceptibles de provoquer une fuite
de données, notamment `close_value` et `sales_cycle_days`,
sont exclues des variables explicatives.

#### Modèles étudiés

- Random Forest Classifier.
- Logistic Regression avec StandardScaler.
- Decision Tree Classifier.

#### Résultats des modèles

| Modèle | Train Accuracy | Test Accuracy | Baseline |
|---|---:|---:|---:|
| Random Forest | 63,1 % | 63,2 % | 63,2 % |
| Logistic Regression | 63,2 % | 62,8 % | 63,2 % |
| Decision Tree | 83,4 % | 51,8 % | 63,2 % |

Aucun des modèles testés ne dépasse la Baseline de
63,2 % dans les conditions expérimentales retenues.

L'arbre de décision sans limitation de profondeur
présente un phénomène de surapprentissage, avec un
écart de 31,6 points de pourcentage entre les scores
d'entraînement et de test.

Une analyse complémentaire de l'influence de la
profondeur maximale de l'arbre met en évidence
l'importance du compromis entre la complexité
du modèle et sa capacité de généralisation.

Ces résultats suggèrent un pouvoir prédictif limité
des variables disponibles avec les modèles testés,
sans démontrer une absence totale de relations
prédictives.

## Validation et reproductibilité

Le projet utilise les scripts de vérification fournis
par l'enseignant :

- `checks.py` : contrôle des fonctions Python et de leur
  conformité aux exigences du cours.
- `selfcheck_project.py` : vérification automatique de
  la structure et de la reproductibilité du projet.

### Vérification standard

```powershell
python selfcheck_project.py
```

### Vérification complète

```powershell
python selfcheck_project.py --run
```

La vérification complète exécute le notebook depuis
un nouveau kernel, dans une copie temporaire du projet.

### Contrôles de validation

- Vérification des fonctions Python.
- Contrôle de l'intégrité et de la conservation des données.
- Vérification des dimensions de la table analytique.
- Contrôle des valeurs manquantes.
- Vérification des indicateurs de performance.
- Contrôle de la cohérence des figures.
- Sauvegarde des figures à une résolution de 300 DPI.
- Utilisation de chemins relatifs.
- Vérification de la sélection des variables explicatives.
- Vérification de la séparation des données d'entraînement
  et de test.
- Contrôle de la cohérence des scores de classification.
- Reproductibilité des expériences de Machine Learning.

### Résultats de la validation

Avant l'intégration de la partie bonus, la vérification
complète du projet a donné les résultats suivants :

- 5 modules Python importables.
- 74 assertions présentes dans le notebook.
- 13 graphiques générés.
- Figures sauvegardées avec une résolution de 300 DPI.
- Utilisation de chemins relatifs.
- Exécution intégrale du notebook depuis un kernel neuf.
- 0 FAIL et 0 WARN dans le rapport de vérification.

La partie bonus ajoute un sixième module Python,
des assertions supplémentaires et une visualisation
complémentaire.

Les résultats de la validation globale seront actualisés
après la vérification complète de cette nouvelle version.

## Dépôt GitHub

Le code source complet du projet, les données, le notebook
et les modules Python sont disponibles dans le dépôt GitHub
public suivant :

**Lien du dépôt :**
[CRM Sales Opportunities Analysis](https://github.com/Mariem-Mallek/crm-sales-opportunities-analysis)

## Utilisation de l'intelligence artificielle

Les outils ChatGPT (OpenAI) et Claude Code (Anthropic)
ont été utilisés comme assistants pour certaines tâches
de programmation, de débogage, d'analyse et de rédaction.

ChatGPT a également accompagné l'adaptation des méthodes
de classification étudiées en cours, la conception du
module `src/model.py` et l'interprétation des résultats
de l'analyse prédictive.

Le détail de leur utilisation, ainsi que les modifications
et les vérifications effectuées par les membres du binôme,
figure dans la section AI Usage Statement du notebook.

## Cadre académique

Ce projet a été réalisé à des fins pédagogiques.

Les résultats de l'analyse descriptive reposent sur
des données fictives et ne constituent pas une
démonstration de relations causales.

L'analyse prédictive constitue une extension pédagogique
fondée sur les méthodes de classification supervisée
étudiées lors de la séance 12.

Les performances obtenues restent limitées aux données,
aux variables explicatives, aux modèles et aux conditions
expérimentales retenues. Elles ne constituent pas une
validation d'un système prédictif destiné à une
utilisation en production.