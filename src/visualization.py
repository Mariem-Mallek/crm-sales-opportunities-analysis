"""Fonctions de visualisation des performances commerciales du CRM.

Chaque fonction reçoit un tableau calculé lors de l'analyse
(section 5), ne modifie pas ses entrées et renvoie une figure.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns


# Palette commune : statuts, couleur principale, groupes (régions, gammes)
STATUS_COLORS = {"Won": "#00b894", "Lost": "#f47230",
                 "Engaging": "#9c9c9c", "Prospecting": "#cfcfcf"}
MAIN_COLOR = "#257de0"
REFERENCE_COLOR = "#666666"
GROUP_COLORS = ["#1757ac", "#ee7fac", "#f2a600"]
REGION_COLORS = dict(zip(["West", "Central", "East"], GROUP_COLORS))
SERIES_COLORS = dict(zip(["GTX", "MG", "GTK"], GROUP_COLORS))
SEQUENTIAL_COLORS = ["#84b9f3", "#519ced", "#2370cd", "#0f4a96"]

# Formats des axes : montants en k$ / M$ et pourcentages
MONEY = mticker.FuncFormatter(
    lambda x, _: f"{x / 1e6:g}M$" if x >= 1e6
    else f"{x / 1e3:g}k$" if x >= 1e3 else f"{x:g}$"
)
PERCENT = mticker.PercentFormatter(decimals=0)


def set_plot_style():
    """Applique un style graphique homogène à toutes les figures."""

    sns.set_theme(style="whitegrid", palette=GROUP_COLORS)
    plt.rcParams.update({"axes.titleweight": "bold",
                         "legend.frameon": False})


def save_figure(fig, path, dpi=300):
    """Sauvegarde une figure en PNG (300 DPI) et renvoie son chemin."""

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
    return path


def _reference_line(ax, value, label, vertical=False):
    """Ajoute une ligne de référence en pointillés (moyenne, seuil)."""

    line = ax.axvline if vertical else ax.axhline
    line(value, color=REFERENCE_COLOR, linestyle="--", label=label)


# 6.1. Performance globale

def plot_status_distribution(status_counts, win_rate):
    """Diagramme en anneau des opportunités selon leur statut."""

    counts = status_counts.reindex(list(STATUS_COLORS))

    fig, ax = plt.subplots(figsize=(7, 6))
    labels = ["Gagnées", "Perdues", "En cours", "Prospection"]
    ax.pie(counts, labels=labels, colors=STATUS_COLORS.values(),
           autopct="%1.1f%%", pctdistance=0.81, startangle=90,
           counterclock=False,
           wedgeprops={"width": 0.38, "edgecolor": "white"})
    ax.text(0, 0, f"{counts.sum()} opportunités\n"
                  f"Taux de réussite : {win_rate:.1f}%",
            ha="center", va="center", fontsize=11)
    ax.set_title("Répartition des opportunités selon leur statut")
    return fig


def plot_monthly_revenue(monthly_performance):
    """Chiffre d'affaires et ventes gagnées par mois de clôture."""

    data = monthly_performance.sort_values("close_month")
    months = data["close_month"].astype(str)
    quarter_end = data["close_month"].dt.month.isin([3, 6, 9, 12])

    fig, (ax_rev, ax_won) = plt.subplots(
        2, 1, figsize=(10, 7), sharex=True,
        gridspec_kw={"height_ratios": [2, 1]})

    ax_rev.plot(months, data["total_revenue"], color=MAIN_COLOR,
                marker="o", label="Chiffre d'affaires")
    ax_rev.scatter(months[quarter_end], data.loc[quarter_end, "total_revenue"],
                   s=120, facecolor="none", edgecolor="black",
                   label="Fin de trimestre", zorder=3)
    _reference_line(ax_rev, data["total_revenue"].mean(), "Moyenne")
    ax_rev.yaxis.set_major_formatter(MONEY)
    ax_rev.set(title="Évolution mensuelle du chiffre d'affaires (2017)",
               ylabel="Chiffre d'affaires ($)", ylim=(0, None))
    ax_rev.legend(loc="lower left", ncol=3)

    ax_won.bar(months, data["won_opportunities"], color=MAIN_COLOR)
    ax_won.set(xlabel="Mois de clôture", ylabel="Ventes gagnées")
    ax_won.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    return fig


# 6.2. Performance des équipes commerciales

def plot_regional_performance(regional_performance, global_win_rate):
    """Petits multiples : CA, taux de réussite et valeur moyenne par région."""

    data = regional_performance.astype({"regional_office": str})
    panels = [("total_revenue", "Chiffre d'affaires ($)", MONEY),
              ("win_rate", "Taux de réussite (%)", PERCENT),
              ("average_deal_value", "Valeur moyenne d'une vente ($)", MONEY)]

    fig, axes = plt.subplots(1, 3, figsize=(13, 3.5), sharey=True)
    for ax, (column, title, formatter) in zip(axes, panels):
        sns.barplot(data=data, y="regional_office", x=column,
                    hue="regional_office", palette=REGION_COLORS,
                    legend=False, ax=ax)
        ax.xaxis.set_major_formatter(formatter)
        ax.set(title=title, xlabel="", ylabel="")
    _reference_line(axes[1], global_win_rate, "Moyenne globale", vertical=True)
    axes[1].legend(loc="lower right")
    fig.tight_layout()
    return fig


def plot_manager_performance(manager_performance, global_win_rate):
    """Bulles : taux de réussite, CA par commercial et volume par manager."""

    data = manager_performance.astype({"regional_office": str})

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(data=data, x="win_rate", y="revenue_per_agent",
                    size="total_opportunities", sizes=(250, 1400),
                    hue="regional_office", palette=REGION_COLORS,
                    alpha=0.8, legend=False, ax=ax)
    for _, row in data.iterrows():
        ax.annotate(f"{row['manager']}\n({row['regional_office']})",
                    (row["win_rate"], row["revenue_per_agent"]),
                    xytext=(0, -35), textcoords="offset points",
                    ha="center", fontsize=9)
    _reference_line(ax, global_win_rate, "Taux de réussite global",
                    vertical=True)
    ax.yaxis.set_major_formatter(MONEY)
    ax.margins(0.15)
    ax.set(title="Performance des équipes par manager "
                 "(taille des bulles = nombre d'opportunités)",
           xlabel="Taux de réussite (%)",
           ylabel="Chiffre d'affaires par commercial ($)")
    ax.legend()
    return fig


def plot_agent_ranking(agent_performance, global_win_rate):
    """Classement des commerciaux : CA (barres) et taux de réussite (points)."""

    data = agent_performance.sort_values("total_revenue", ascending=False)
    above = data["win_rate"] >= global_win_rate

    fig, (ax_rev, ax_win) = plt.subplots(
        1, 2, figsize=(12, 10), sharey=True,
        gridspec_kw={"width_ratios": [1.6, 1]})

    ax_rev.barh(data["sales_agent"], data["total_revenue"], color=MAIN_COLOR)
    ax_rev.invert_yaxis()
    ax_rev.xaxis.set_major_formatter(MONEY)
    ax_rev.set(title="Chiffre d'affaires réalisé", xlabel="CA ($)")

    ax_win.scatter(data["win_rate"], data["sales_agent"], s=60,
                   c=above.map({True: STATUS_COLORS["Won"],
                                False: STATUS_COLORS["Lost"]}))
    _reference_line(ax_win, global_win_rate, "Moyenne globale", vertical=True)
    ax_win.xaxis.set_major_formatter(PERCENT)
    ax_win.set(title="Taux de réussite", xlabel="Taux de réussite (%)")
    ax_win.legend(loc="lower right")
    fig.tight_layout()
    return fig


# 6.3. Performance des produits

def plot_product_revenue_contribution(product_performance):
    """Pareto : part du CA par produit (barres) et part cumulée (courbe)."""

    data = product_performance.sort_values("revenue_share", ascending=False)
    data = data.astype({"series": str})

    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.barplot(data=data, x="product", y="revenue_share", hue="series",
                palette=SERIES_COLORS, ax=ax)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", padding=3)
    ax.plot(data["product"], data["revenue_share"].cumsum(),
            color=REFERENCE_COLOR, marker="o", label="Part cumulée")
    ax.yaxis.set_major_formatter(PERCENT)
    ax.set(title="Contribution des produits et des gammes au CA",
           xlabel="", ylabel="Part du chiffre d'affaires (%)", ylim=(0, 105))
    ax.tick_params(axis="x", rotation=20)
    ax.legend(title="Gamme", loc="center right")
    return fig


def plot_product_win_rates(product_performance, global_win_rate):
    """Barres empilées à 100 % : ventes gagnées et perdues par produit."""

    data = product_performance.sort_values("win_rate")
    names = data["product"] + " (n = "         + data["closed_opportunities"].astype(str) + ")"

    fig, ax = plt.subplots(figsize=(10, 5))
    won = ax.barh(names, data["win_rate"],
                  color=STATUS_COLORS["Won"], label="Gagnées")
    ax.barh(names, 100 - data["win_rate"], left=data["win_rate"],
            color=STATUS_COLORS["Lost"], label="Perdues")
    ax.bar_label(won, fmt="%.1f%%", label_type="center", color="white")
    _reference_line(ax, global_win_rate, "Taux global", vertical=True)
    ax.xaxis.set_major_formatter(PERCENT)
    ax.set(title="Taux de réussite par produit (opportunités clôturées)",
           xlabel="Part des opportunités clôturées (%)", xlim=(0, 100))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
    return fig


def plot_price_ratio_distribution(df, product_order):
    """Violons des ratios montant / prix catalogue des ventes gagnées."""

    data = df.loc[df["is_won"], ["product", "series", "price_ratio"]]
    data = data.dropna().astype({"series": str})

    fig, ax = plt.subplots(figsize=(11, 5.5))
    sns.violinplot(data=data, x="product", y="price_ratio", hue="series",
                   palette=SERIES_COLORS, order=product_order,
                   inner="quartile", cut=0, ax=ax)
    _reference_line(ax, 1, "Prix catalogue (ratio = 1)")
    ax.set(title="Distribution des ratios tarifaires par produit",
           xlabel="", ylabel="Montant de vente / prix catalogue")
    ax.tick_params(axis="x", rotation=20)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1))
    return fig


# 6.4. Caractéristiques des entreprises clientes

def plot_sector_heatmap(sector_performance):
    """Carte de chaleur : couleurs = score z par colonne, texte = valeurs."""

    columns = {"total_opportunities": "Opportunités",
               "revenue_share": "Part du CA (%)",
               "win_rate": "Taux de réussite (%)",
               "average_deal_value": "Valeur moyenne ($)",
               "average_sales_cycle": "Cycle moyen (jours)"}
    values = sector_performance.astype({"sector": str}) \
        .set_index("sector")[list(columns)].astype(float)
    z_scores = (values - values.mean()) / values.std()

    fig, ax = plt.subplots(figsize=(10, 6.5))
    sns.heatmap(z_scores.rename(columns=columns),
                annot=values.round({"revenue_share": 1, "win_rate": 1,
                                    "average_deal_value": 0,
                                    "average_sales_cycle": 1}),
                fmt="g", cmap="RdBu", center=0, vmin=-2.5, vmax=2.5,
                linewidths=2, cbar_kws={"label": "Écart à la moyenne "
                                                 "(score z)"}, ax=ax)
    ax.set(title="Performance commerciale par secteur d'activité",
           xlabel="", ylabel="")
    return fig


def plot_company_segments(segments, global_win_rate):
    """
    Petits multiples par segmentation (taille, revenu, ancienneté) :
    CA moyen par entreprise (haut) et taux de réussite (bas).
    `segments` associe un titre à un couple (tableau, colonne).
    """

    fig, axes = plt.subplots(2, len(segments), figsize=(14, 7.5),
                             sharex="col", sharey="row")

    for col, (title, (table, category)) in enumerate(segments.items()):
        data = table.astype({category: str})

        bars = axes[0, col].bar(data[category], data["revenue_per_company"],
                                color=SEQUENTIAL_COLORS)
        axes[0, col].bar_label(bars, labels=[f"n = {n}" for n in
                                             data["company_count"]])
        axes[0, col].set_title(title)

        axes[1, col].plot(data[category], data["win_rate"],
                          color=MAIN_COLOR, marker="o", markersize=9)
        _reference_line(axes[1, col], global_win_rate, "Taux global")
        axes[1, col].tick_params(axis="x", rotation=15)

    axes[0, 0].yaxis.set_major_formatter(MONEY)
    axes[0, 0].set_ylabel("CA moyen par entreprise ($)")
    axes[1, 0].yaxis.set_major_formatter(PERCENT)
    axes[1, 0].set(ylabel="Taux de réussite (%)", ylim=(55, 72))
    axes[1, 0].legend(loc="lower left")
    fig.suptitle("Performance selon le profil des entreprises clientes "
                 "(n = nombre d'entreprises)", fontweight="bold")
    fig.tight_layout()
    return fig


# 6.5. Cycles de vente

def plot_cycle_by_status(df):
    """Boîtes à moustaches et histogrammes des durées selon le statut."""

    data = df.loc[df["is_closed"], ["deal_stage", "sales_cycle_days"]]
    data = data.dropna().astype({"deal_stage": str,
                                 "sales_cycle_days": float})
    palette = {s: STATUS_COLORS[s] for s in ["Won", "Lost"]}

    fig, (ax_box, ax_hist) = plt.subplots(
        1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1, 1.5]})

    sns.boxplot(data=data, x="deal_stage", y="sales_cycle_days",
                hue="deal_stage", palette=palette, showmeans=True,
                meanprops={"markerfacecolor": "white",
                           "markeredgecolor": "black"}, ax=ax_box)
    ax_box.set(title="Durée des cycles selon le statut (losange = moyenne)",
               xlabel="", ylabel="Durée du cycle (jours)")

    sns.histplot(data=data, x="sales_cycle_days", hue="deal_stage",
                 palette=palette, binwidth=7, element="step", ax=ax_hist)
    ax_hist.set(title="Distribution des durées (classes de 7 jours)",
                xlabel="Durée du cycle (jours)",
                ylabel="Nombre d'opportunités")
    fig.tight_layout()
    return fig


def plot_win_rate_by_cycle(cycle_performance, global_win_rate):
    """Taux de réussite selon la catégorie de durée du cycle."""

    labels = {"Short": "Court\n(≤ 30 j)", "Medium": "Moyen\n(31–60 j)",
              "Long": "Long\n(61–90 j)", "Very Long": "Très long\n(> 90 j)"}
    data = cycle_performance.astype({"cycle_category": str})

    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.bar(data["cycle_category"].map(labels), data["win_rate"],
                  color=SEQUENTIAL_COLORS)
    ax.bar_label(bars, label_type="center", color="white",
                 labels=[f"{w:.1f}%\nn = {n}" for w, n in
                         zip(data["win_rate"],
                             data["closed_opportunities"])])
    _reference_line(ax, global_win_rate, "Taux global")
    ax.yaxis.set_major_formatter(PERCENT)
    ax.set(title="Taux de réussite selon la durée du cycle de vente",
           xlabel="Catégorie de durée", ylabel="Taux de réussite (%)")
    ax.legend(loc="upper left")
    return fig


def plot_cycle_vs_value(df, correlation_table):
    """Nuage de points durée / montant des ventes gagnées (échelle log)."""

    data = df.loc[df["is_won"], ["sales_cycle_days", "close_value", "series"]]
    data = data.dropna().astype({"series": str, "sales_cycle_days": float})
    r = correlation_table.set_index("Method")["Correlation"]

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=data, x="sales_cycle_days", y="close_value",
                    hue="series", palette=SERIES_COLORS, s=14, alpha=0.45,
                    edgecolor="none", ax=ax)
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(MONEY)
    ax.set(title=f"Durée du cycle et montant des ventes gagnées "
                 f"(Pearson = {r['Pearson']:.3f}, "
                 f"Spearman = {r['Spearman']:.3f})",
           xlabel="Durée du cycle (jours)",
           ylabel="Montant de la vente ($, échelle log)")
    ax.legend(title="Gamme", loc="upper left", bbox_to_anchor=(1.01, 1))
    return fig


def plot_tree_depth_performance(results):
    """Visualiser les performances selon la profondeur de l'arbre."""

    fig, ax = plt.subplots(figsize=(10, 6))

    depths = results["max_depth"].astype(str)

    ax.plot(
        depths,
        results["train"] * 100,
        marker="o",
        label="Train Accuracy"
    )

    ax.plot(
        depths,
        results["test"] * 100,
        marker="s",
        label="Test Accuracy"
    )

    ax.axhline(
        y=results["baseline"].iloc[0] * 100,
        color="gray",
        linestyle="--",
        label="Baseline"
    )

    ax.set_title(
        "Decision Tree Performance by Maximum Depth"
    )

    ax.set_xlabel("Maximum Depth")
    ax.set_ylabel("Accuracy (%)")

    ax.legend()
    ax.grid(alpha=0.3)

    fig.tight_layout()

    return fig