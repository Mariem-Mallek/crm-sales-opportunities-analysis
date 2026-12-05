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

## Équipe

- Mariem Mallek
- Sarra Zekri

## Problématique

Quels facteurs liés aux équipes commerciales, aux produits,
aux caractéristiques des clients et aux cycles de vente
sont associés à la performance commerciale et à la réussite
des opportunités de vente B2B ?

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

Le projet est organisé en sept phases :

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
   les principaux résultats.

7. **Conclusion générale :** synthèse des résultats,
   recommandations commerciales, limites et perspectives.

Des contrôles de validation sont intégrés tout au long
du notebook afin de garantir la cohérence des traitements
et des résultats.

## Technologies utilisées

- Python 3.13.12
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Pillow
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

Les données nettoyées, la table analytique enrichie
et les figures sont générées lors de l'exécution
du notebook.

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
│   └── validation.py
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

## Principaux résultats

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

### Résultats de la validation

- 5 modules Python importables.
- 74 assertions présentes dans le notebook.
- 13 graphiques générés.
- Figures sauvegardées avec une résolution de 300 DPI.
- Utilisation de chemins relatifs.
- Exécution intégrale du notebook depuis un kernel neuf.
- 0 FAIL et 0 WARN dans le rapport de vérification.

## Utilisation de l'intelligence artificielle

Les outils ChatGPT (OpenAI) et Claude Code (Anthropic)
ont été utilisés comme assistants pour certaines tâches
de programmation, de débogage, d'analyse et de rédaction.

Le détail de leur utilisation, ainsi que les modifications
et les vérifications effectuées par les membres du binôme,
figure dans la section AI Usage Statement du notebook.

## Cadre académique

Ce projet a été réalisé à des fins pédagogiques.
Les résultats reposent sur une analyse descriptive
de données fictives et ne constituent pas une démonstration
de relations causales.