"""Fonctions de transformation et d'enrichissement des données CRM."""

import pandas as pd


def enrich_sales_pipeline(pipeline, accounts, products, sales_teams):
    """
    Enrichit les opportunités commerciales avec les informations
    des entreprises, des produits et des équipes de vente.

    Les jointures préservent toutes les opportunités ainsi que
    les tables reçues en paramètres.
    """

    df = pipeline.copy()

    # Jointure avec les entreprises clientes
    df = df.merge(
        accounts,
        on="account",
        how="left",
        validate="many_to_one"
    )

    # Jointure avec les produits
    df = df.merge(
        products,
        on="product",
        how="left",
        validate="many_to_one"
    )

    # Jointure avec les équipes commerciales
    df = df.merge(
        sales_teams,
        on="sales_agent",
        how="left",
        validate="many_to_one"
    )

    return df


def create_derived_features(df):
    """
    Crée les variables dérivées nécessaires à l'analyse
    des performances commerciales sans modifier la table originale.
    """

    df = df.copy()

    # Indicateurs de statut des opportunités
    df["is_closed"] = df["deal_stage"].isin(["Won", "Lost"])
    df["is_won"] = df["deal_stage"].eq("Won")

    # Durée du cycle de vente en jours
    df["sales_cycle_days"] = (
        df["close_date"] - df["engage_date"]
    ).dt.days.astype("Int64")

    # Chiffre d'affaires réalisé
    df["realized_revenue"] = df["close_value"].where(
        df["is_won"], 0
    )

    # Rapport entre le montant réalisé et le prix catalogue
    df["price_ratio"] = df["close_value"].div(
        df["sales_price"].where(df["sales_price"] > 0)
    ).where(df["is_won"])

    # Variables temporelles
    df["close_year"] = df["close_date"].dt.year.astype("Int64")
    df["close_month"] = df["close_date"].dt.to_period("M")
    df["close_quarter"] = df["close_date"].dt.to_period("Q")

    # Ancienneté de l'entreprise au moment de l'engagement
    # Ancienneté de l'entreprise au moment de l'engagement
    company_age = (
        df["engage_date"].dt.year - df["year_established"]
    ).astype("Int64")

    # Traitement des anciennetés négatives comme valeurs manquantes
    df["company_age"] = company_age.mask(company_age.lt(0))

    return df