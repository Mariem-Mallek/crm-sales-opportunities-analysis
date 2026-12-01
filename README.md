# CRM Sales Opportunities Analysis

## Présentation du projet

Projet réalisé dans le cadre du cours Python for Data Science
du Master 1 AIDA à l'Université Paris Dauphine - PSL,
Campus de Tunis (2026-2027).

Ce projet vise à analyser les opportunités commerciales B2B
afin de mieux comprendre les performances des ventes,
les taux de conversion et les cycles commerciaux.

## Équipe

- Mariem Mallek
- Sarra Zekri

## Source des données

- Dataset : CRM Sales Opportunities
- Source : Maven Analytics
- Lien : https://mavenanalytics.io/data-playground/crm-sales-opportunities
- Licence : à confirmer
- Version : à documenter

### Fichiers de données

- accounts.csv
- products.csv
- sales_teams.csv
- sales_pipeline.csv
- data_dictionary.csv

## Technologies utilisées

- Python 3.13.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Git et GitHub

## Installation et configuration

### 1. Cloner le repository

```bash
git clone URL_DU_REPOSITORY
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
python -m ipykernel install --user --name crm-sales --display-name "Python 3.13 - CRM Sales"
```

### 6. Exécuter le projet

Ouvrir project.ipynb, sélectionner le kernel
Python 3.13 - CRM Sales et exécuter les cellules.

## Structure du projet

- data/raw/ : données originales
- data/processed/ : données nettoyées et transformées
- src/ : modules Python réutilisables
- project.ipynb : notebook principal
- requirements.txt : dépendances du projet
- README.md : documentation
- .gitignore : fichiers exclus du versionnement
- .python-version : version de Python
