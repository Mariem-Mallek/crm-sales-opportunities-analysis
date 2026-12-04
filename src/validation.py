"""Fonctions de validation des données et des indicateurs commerciaux."""

import pandas as pd
import numpy as np


def validate_analytical_table(df, pipeline):
    """
    Vérifie l'intégrité de la table analytique et la cohérence
    des variables dérivées selon les règles métier.
    """

    closed = df["deal_stage"].isin(["Won", "Lost"])
    won = df["deal_stage"].eq("Won")
    opened = df["deal_stage"].isin(["Engaging", "Prospecting"])

    # Contrôles d'intégrité et de cohérence métier
    checks = {
        "Row count preserved":
            len(df) == len(pipeline),

        "Unique opportunity IDs":
            df["opportunity_id"].is_unique
            and df["opportunity_id"].notna().all(),

        "Opportunity IDs preserved":
            set(df["opportunity_id"]) == set(pipeline["opportunity_id"]),

        "Valid deal stages":
            df["deal_stage"].isin(
                ["Won", "Lost", "Engaging", "Prospecting"]
            ).all(),

        "Valid closed indicator":
            df["is_closed"].eq(closed).all(),

        "Valid won indicator":
            df["is_won"].eq(won).all(),

        "Nonnegative sales cycles":
            df["sales_cycle_days"].dropna().ge(0).all(),

        "Closed opportunities with sales cycle":
            df.loc[closed, "sales_cycle_days"].notna().all(),

        "Open opportunities without sales cycle":
            df.loc[opened, "sales_cycle_days"].isna().all(),

        "Positive revenue for won deals":
            df.loc[won, "realized_revenue"].gt(0).all()
            and df.loc[won, "realized_revenue"].notna().all(),

        "Zero revenue for non-won deals":
            df.loc[~won, "realized_revenue"].eq(0).all(),

        "Total revenue preserved":
            np.isclose(
                df["realized_revenue"].sum(),
                pipeline.loc[
                    pipeline["deal_stage"].eq("Won"),
                    "close_value"
                ].sum()
            ),

        "Valid price ratios":
            df.loc[won, "price_ratio"].notna().all()
            and df.loc[won, "price_ratio"].gt(0).all()
            and np.isfinite(df.loc[won, "price_ratio"]).all()
            and df.loc[~won, "price_ratio"].isna().all(),

        "Nonnegative company age":
            df["company_age"].dropna().ge(0).all(),

        "Open opportunities without closing period":
            df.loc[
                opened,
                ["close_year", "close_month", "close_quarter"]
            ].isna().all().all()
    }

    return pd.DataFrame({
        "Check": list(checks.keys()),
        "Passed": list(checks.values())
    })