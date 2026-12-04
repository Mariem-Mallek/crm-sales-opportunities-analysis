"""
Module de nettoyage et de contrôle de la qualité des données.

Ce module regroupe des fonctions réutilisables permettant de :
- analyser les valeurs manquantes et les doublons ;
- normaliser les variables textuelles et catégorielles ;
- convertir et vérifier les dates ;
- détecter les valeurs atypiques et les incohérences numériques ;
- vérifier l'intégrité des clés et des relations entre les tables ;
- comparer la qualité des données avant et après nettoyage ;
- sauvegarder les données nettoyées.

Les données brutes sont préservées durant les traitements.
"""

from pathlib import Path

import pandas as pd


def clean_text_columns(df):
    """Supprime les espaces en début et en fin des valeurs textuelles."""
    df = df.copy()

    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].str.strip()

    return df


def count_unmatched(df, column, reference, reference_column):
    """Compte les valeurs non nulles absentes de la table de référence."""
    values = df[column].dropna()

    return int((~values.isin(reference[reference_column])).sum())


def parse_dates(df, columns, date_format="%Y-%m-%d"):
    """Convertit les colonnes en dates et signale les formats invalides."""
    df = df.copy()

    for col in columns:
        parsed = pd.to_datetime(
            df[col],
            format=date_format,
            errors="coerce"
        )

        n_new_nat = int(parsed.isna().sum() - df[col].isna().sum())

        if n_new_nat:
            raise ValueError(
                f"{col}: {n_new_nat} dates do not match {date_format}"
            )

        df[col] = parsed

    return df


def iqr_outlier_mask(series, k=1.5):
    """Identifie les valeurs atypiques selon la méthode de l'écart interquartile."""
    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1

    return (series < q1 - k * iqr) | (series > q3 + k * iqr)


def save_tables(tables, folder):
    """Sauvegarde chaque table nettoyée dans un fichier CSV."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    for name, df in tables.items():
        df.to_csv(
            folder / f"{name}_clean.csv",
            index=False
        )


def missing_report(tables):
    """Calcule le nombre et le pourcentage de valeurs manquantes par colonne."""
    return pd.concat(
        {
            name: pd.DataFrame({
                "Missing": df.isna().sum(),
                "Missing (%)": df.isna().mean() * 100
            })
            for name, df in tables.items()
        },
        names=["Table", "Column"]
    ).round(2)


def duplicate_report(tables, keys):
    """Identifie les doublons exacts, les clés répétées et les clés manquantes."""
    return pd.DataFrame([
        {
            "Table": name,
            "Exact duplicates": df.duplicated().sum(),
            "Repeated keys": df.duplicated(subset=keys[name]).sum(),
            "Missing keys": df[keys[name]].isna().sum().sum()
        }
        for name, df in tables.items()
    ]).set_index("Table")


def normalize_labels(series, replacements=None, case=None):
    """Harmonise les libellés et corrige les erreurs orthographiques connues."""
    result = series.str.strip()

    if case == "lower":
        result = result.str.lower()

    elif case == "title":
        result = result.str.title()

    return result.replace(replacements or {})


def quality_summary(before, after):
    """Compare les dimensions, les doublons et les valeurs manquantes
    avant et après le nettoyage.
    """
    return pd.DataFrame([
        {
            "Table": name,
            "Rows before": len(df),
            "Rows after": len(after[name]),
            "Rows removed": len(df) - len(after[name]),
            "Duplicates before": df.duplicated().sum(),
            "Duplicates after": after[name].duplicated().sum(),
            "Missing before": df.isna().sum().sum(),
            "Missing after": after[name].isna().sum().sum()
        }
        for name, df in before.items()
    ]).set_index("Table")


def key_is_valid(df, columns):
    """Vérifie que les clés sont renseignées, non vides et uniques."""
    values = df[columns]

    return bool(
        values.notna().all().all()
        and all(
            values[col]
            .astype("string")
            .str.strip()
            .ne("")
            .fillna(False)
            .all()
            for col in columns
        )
        and not df.duplicated(subset=columns).any()
    )


def numeric_quality_report(tables, rules):
    """Identifie les valeurs numériques invalides et manquantes
    selon les règles définies, sans modifier les données.
    """
    rows = []

    for name, columns in rules.items():
        for col, rule in columns.items():

            original = tables[name][col]
            numeric = pd.to_numeric(original, errors="coerce")

            valid = (
                numeric.notna()
                & ~numeric.isin([float("inf"), float("-inf")])
            )

            valid = valid & (numeric >= rule["min"])

            if "max" in rule:
                valid = valid & (numeric <= rule["max"])

            if rule.get("integer", False):
                valid = valid & (numeric % 1 == 0)

            invalid = original.notna() & ~valid.fillna(False)
            missing = int(original.isna().sum())

            rows.append({
                "Table": name,
                "Column": col,
                "Invalid": int(invalid.sum()),
                "Missing": missing,
                "Required": rule.get("required", True)
            })

    return pd.DataFrame(rows)