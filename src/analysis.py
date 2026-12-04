"""Fonctions d'analyse des performances commerciales du CRM."""

import pandas as pd
import numpy as np


def compute_global_kpis(df):
    """
    Calcule les principaux indicateurs de performance commerciale
    à partir de la table analytique enrichie.
    """

    # Identification des opportunités par statut
    closed = df.loc[df["is_closed"]]
    won = df.loc[df["is_won"]]
    lost = df.loc[df["deal_stage"].eq("Lost")]

    # Calcul des indicateurs globaux
    kpis = {
        "Total Opportunities": len(df),

        "Closed Opportunities": len(closed),

        "Open Opportunities": len(df) - len(closed),

        "Won Opportunities": len(won),

        "Lost Opportunities": len(lost),

        "Win Rate (%)":
            len(won) / len(closed) * 100
            if len(closed) > 0 else np.nan,

        "Total Revenue":
            df["realized_revenue"].sum(),

        "Average Deal Value":
            won["close_value"].mean(),

        "Average Sales Cycle (days)":
            closed["sales_cycle_days"].mean(),

        "Average Price Ratio":
            won["price_ratio"].mean()
    }

    return pd.DataFrame({
        "KPI": list(kpis.keys()),
        "Value": list(kpis.values())
    })


def compute_group_performance(df, group_by):
    """
    Calcule les indicateurs de performance commerciale
    selon une ou plusieurs variables de regroupement.
    """

    # Préparation des données
    data = df.copy()

    data["is_lost"] = data["deal_stage"].eq("Lost")

    data["won_deal_value"] = data["close_value"].where(
        data["is_won"]
    )

    # Agrégation des indicateurs par groupe
    performance = data.groupby(
        group_by,
        observed=True,
        dropna=False
    ).agg(
        total_opportunities=("opportunity_id", "count"),
        closed_opportunities=("is_closed", "sum"),
        won_opportunities=("is_won", "sum"),
        lost_opportunities=("is_lost", "sum"),
        total_revenue=("realized_revenue", "sum"),
        average_deal_value=("won_deal_value", "mean"),
        average_sales_cycle=("sales_cycle_days", "mean"),
        average_price_ratio=("price_ratio", "mean")
    ).reset_index()

    # Calcul du nombre d'opportunités ouvertes
    performance["open_opportunities"] = (
        performance["total_opportunities"]
        - performance["closed_opportunities"]
    )

    # Calcul du taux de réussite
    performance["win_rate"] = (
        performance["won_opportunities"]
        / performance["closed_opportunities"].replace(0, np.nan)
        * 100
    )

    # Contribution au chiffre d'affaires global
    total_revenue = data["realized_revenue"].sum()

    performance["revenue_share"] = (
        performance["total_revenue"] / total_revenue * 100
        if total_revenue > 0 else np.nan
    )

    # Classement par chiffre d'affaires décroissant
    return performance.sort_values(
        "total_revenue",
        ascending=False
    ).reset_index(drop=True)



def compute_pricing_performance(df):
    """
    Analyse les écarts entre les montants des ventes gagnées
    et les prix catalogue pour chaque produit.
    """

    # Sélection des ventes gagnées avec un ratio valide
    data = df.loc[
        df["is_won"] & df["price_ratio"].notna()
    ].copy()

    # Identification des écarts tarifaires
    data["at_catalog_price"] = np.isclose(
        data["price_ratio"], 1
    )

    data["below_catalog_price"] = (
        data["price_ratio"].lt(1)
        & ~data["at_catalog_price"]
    )

    data["above_catalog_price"] = (
        data["price_ratio"].gt(1)
        & ~data["at_catalog_price"]
    )

    # Agrégation des indicateurs tarifaires
    performance = data.groupby(
        "product",
        observed=True
    ).agg(
        won_deals=("opportunity_id", "count"),
        catalog_price=("sales_price", "first"),
        average_sale_value=("close_value", "mean"),
        average_ratio=("price_ratio", "mean"),
        median_ratio=("price_ratio", "median"),
        std_ratio=("price_ratio", "std"),
        min_ratio=("price_ratio", "min"),
        max_ratio=("price_ratio", "max"),
        below_price_pct=("below_catalog_price", "mean"),
        at_price_pct=("at_catalog_price", "mean"),
        above_price_pct=("above_catalog_price", "mean")
    ).reset_index()

    # Conversion des proportions en pourcentages
    percentage_columns = [
        "below_price_pct",
        "at_price_pct",
        "above_price_pct"
    ]

    performance[percentage_columns] *= 100

    # Calcul de l'écart tarifaire moyen
    performance["average_price_gap_pct"] = (
        performance["average_ratio"] - 1
    ) * 100

    return performance.sort_values(
        "average_price_gap_pct",
        ascending=False
    ).reset_index(drop=True)


def compute_company_size_performance(df):
    """
    Segmente les entreprises selon leur nombre d'employés
    et calcule les performances commerciales par catégorie.
    """

    data = df.copy()

    # Segmentation selon le nombre d'employés
    data["company_size"] = pd.cut(
        data["employees"],
        bins=[0, 10, 50, 250, 5000, np.inf],
        labels=["Micro", "Small", "Medium", "Large", "Very Large"],
        right=False
    )

    # Calcul des performances par catégorie
    performance = compute_group_performance(
        data,
        "company_size"
    )

    # Comptage des entreprises distinctes par catégorie
    company_counts = data.groupby(
        "company_size",
        observed=True,
        dropna=False
    )["account"].nunique().reset_index(name="company_count")

    # Enrichissement avec le nombre d'entreprises
    performance = performance.merge(
        company_counts,
        on="company_size",
        how="left",
        validate="one_to_one"
    )

    # Calcul du chiffre d'affaires moyen par entreprise
    performance["revenue_per_company"] = (
        performance["total_revenue"]
        / performance["company_count"].replace(0, np.nan)
    )

    return performance.sort_values(
        "company_size"
    ).reset_index(drop=True)

def compute_company_revenue_performance(df):
    """
    Segmente les entreprises selon les quartiles de leur
    revenu annuel et calcule les performances commerciales
    de chaque catégorie.
    """

    data = df.copy()

    # Sélection des entreprises distinctes
    companies = data[["account", "revenue"]].drop_duplicates(
        subset="account"
    ).copy()

    # Segmentation du revenu annuel en quartiles
    companies["revenue_category"], bins = pd.qcut(
        companies["revenue"],
        q=4,
        labels=[
            "Low Revenue",
            "Medium Revenue",
            "High Revenue",
            "Very High Revenue"
        ],
        retbins=True
    )

    # Association des catégories aux opportunités
    data = data.merge(
        companies[["account", "revenue_category"]],
        on="account",
        how="left",
        validate="many_to_one"
    )

    # Calcul des performances par catégorie de revenu
    performance = compute_group_performance(
        data,
        "revenue_category"
    )

    # Comptage des entreprises distinctes
    company_counts = data.groupby(
        "revenue_category",
        observed=True,
        dropna=False
    )["account"].nunique().reset_index(name="company_count")

    performance = performance.merge(
        company_counts,
        on="revenue_category",
        how="left",
        validate="one_to_one"
    )

    # Calcul du chiffre d'affaires moyen par entreprise
    performance["revenue_per_company"] = (
        performance["total_revenue"]
        / performance["company_count"].replace(0, np.nan)
    )

    return performance.sort_values(
        "revenue_category"
    ).reset_index(drop=True)


def compute_company_age_performance(df):
    """
    Segmente les entreprises selon leur ancienneté
    au moment de l'engagement commercial et calcule
    les performances de chaque catégorie.
    """

    # Sélection des anciennetés valides
    data = df.loc[df["company_age"].notna()].copy()

    # Segmentation selon l'ancienneté
    data["age_category"] = pd.cut(
        data["company_age"],
        bins=[0, 5, 15, 30, np.inf],
        labels=[
            "Young",
            "Developing",
            "Established",
            "Mature"
        ],
        right=False
    )

    # Calcul des performances par catégorie
    performance = compute_group_performance(
        data,
        "age_category"
    )

    # Comptage des entreprises distinctes par catégorie
    company_counts = data.groupby(
        "age_category",
        observed=True
    )["account"].nunique().reset_index(name="company_count")

    # Enrichissement des résultats
    performance = performance.merge(
        company_counts,
        on="age_category",
        how="left",
        validate="one_to_one"
    )

    # Calcul du chiffre d'affaires moyen par entreprise
    performance["revenue_per_company"] = (
        performance["total_revenue"]
        / performance["company_count"].replace(0, np.nan)
    )

    return performance.sort_values(
        "age_category"
    ).reset_index(drop=True)


def compute_sales_cycle_statistics(df):
    """
    Calcule les statistiques descriptives des durées
    des cycles de vente selon le statut de clôture.
    """

    # Sélection des opportunités clôturées
    data = df.loc[
        df["is_closed"] & df["sales_cycle_days"].notna()
    ].copy()

    # Regroupement des opportunités par statut
    groups = data.groupby(
        "deal_stage",
        observed=True
    )["sales_cycle_days"]

    # Calcul des statistiques descriptives
    statistics = groups.agg(
        opportunity_count="count",
        mean_days="mean",
        median_days="median",
        std_days="std",
        min_days="min",
        max_days="max"
    )

    # Calcul des quartiles
    statistics["q1_days"] = groups.quantile(0.25)
    statistics["q3_days"] = groups.quantile(0.75)

    # Calcul de l'écart interquartile
    statistics["iqr_days"] = (
        statistics["q3_days"] - statistics["q1_days"]
    )

    return statistics.reset_index()


def compute_cycle_duration_performance(df):
    """
    Segmente les opportunités clôturées selon la durée
    de leur cycle de vente et compare leurs performances.
    """

    # Sélection des opportunités clôturées
    data = df.loc[
        df["is_closed"] & df["sales_cycle_days"].notna()
    ].copy()

    # Segmentation selon la durée du cycle
    data["cycle_category"] = pd.cut(
        data["sales_cycle_days"],
        bins=[0, 30, 60, 90, np.inf],
        labels=["Short", "Medium", "Long", "Very Long"],
        include_lowest=True
    )

    # Calcul des performances par catégorie
    performance = compute_group_performance(
        data,
        "cycle_category"
    )

    return performance.sort_values(
        "cycle_category"
    ).reset_index(drop=True)


def compute_cycle_revenue_correlation(df):
    """
    Calcule les coefficients de corrélation de Pearson
    et de Spearman entre la durée du cycle de vente
    et le montant des ventes gagnées.
    """

    # Sélection des ventes gagnées
    data = df.loc[
        df["is_won"],
        ["sales_cycle_days", "close_value"]
    ].dropna().copy()

    # Calcul des coefficients de corrélation
    pearson = data["sales_cycle_days"].corr(
        data["close_value"],
        method="pearson"
    )

    spearman = data["sales_cycle_days"].corr(
        data["close_value"],
        method="spearman"
    )

    return pd.DataFrame({
        "Method": ["Pearson", "Spearman"],
        "Correlation": [pearson, spearman],
        "Observations": [len(data), len(data)]
    })