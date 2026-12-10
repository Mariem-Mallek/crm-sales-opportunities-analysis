"""Analyse prédictive des opportunités commerciales."""

import pandas as pd
from sklearn.base import clone
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def prepare(table):
    """Préparer les données sans modifier la table originale."""

    data = table.copy()

    # Remplacement des valeurs manquantes de l'ancienneté
    # par une valeur conventionnelle
    data["company_age"] = data["company_age"].fillna(-1)

    return data


def evaluate(table, features, model):
    """Entraîner un modèle et retourner ses trois scores."""

    # Préparation des données
    data = prepare(table)

    # Encodage des variables catégorielles
    X = pd.get_dummies(
        data[features],
        columns=data[features].select_dtypes(
            exclude="number"
        ).columns.tolist(),
        drop_first=True,
        dtype=int
    )

    # Variable cible
    y = data["is_won"]

    # Séparation des données
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Entraînement d'une copie du modèle
    model = clone(model)
    model.fit(X_train, y_train)

    # Calcul des scores
    train = accuracy_score(y_train, model.predict(X_train))
    test = accuracy_score(y_test, model.predict(X_test))
    baseline = max(y_test.mean(), 1 - y_test.mean())

    # Retourner les résultats
    return {
        "train": round(float(train), 3),
        "test": round(float(test), 3),
        "baseline": round(float(baseline), 3)
    }