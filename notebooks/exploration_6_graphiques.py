import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from config import DATA_PROCESSED_DIR, FIGURES_DIR

sns.set_theme(style="whitegrid")
df = pd.read_parquet(DATA_PROCESSED_DIR / "baac_78_merged.parquet")
df_feat = pd.read_parquet(DATA_PROCESSED_DIR / "baac_78_features.parquet")

fig, ax1 = plt.subplots(figsize=(8, 4))
yearly = df.groupby("annee")["grave"].agg(effectif="count", taux="mean").reset_index()
sns.barplot(data=yearly, x="annee", y="effectif", color="#4C72B0", ax=ax1)
ax1.set_ylabel("Nombre d'usagers")
ax2 = ax1.twinx()
ax2.plot(range(len(yearly)), yearly["taux"] * 100, color="#DD8452", marker="o", linewidth=2.5)
ax2.set_ylabel("Part de cas graves (%)")
ax2.set_ylim(0, max(yearly["taux"] * 100) * 1.4)
plt.title("Graphique 1 : Effectifs et part de cas graves par année (Dép. 78)")
plt.savefig(FIGURES_DIR / "01_effectifs_par_annee.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 4))
missing_pct = (df_feat.drop(columns=["Num_Acc", "annee", "grave"]).isna().mean() * 100).sort_values(ascending=False)
missing_pct = missing_pct[missing_pct > 0]
if len(missing_pct) > 0:
    sns.barplot(x=missing_pct.values, y=missing_pct.index, color="#C44E52", ax=ax)
ax.set_xlabel("Part de valeurs manquantes (%)")
ax.set_title("Graphique 2 : Taux de valeurs manquantes après nettoyage des codes -1")
plt.savefig(FIGURES_DIR / "02_valeurs_manquantes.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 4))
sns.kdeplot(data=df_feat, x="age", hue="grave", common_norm=False, fill=True, ax=ax)
ax.set_title("Graphique 3 : Distribution de l'âge selon la gravité (0=Léger/Indemne, 1=Tué/Hospitalisé)")
plt.savefig(FIGURES_DIR / "03_distribution_age.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(9, 4))
hourly = df_feat.groupby("heure")["grave"].agg(count="count", rate="mean").reset_index()
sns.lineplot(data=hourly, x="heure", y=hourly["rate"] * 100, marker="o", ax=ax)
ax.set_xticks(range(0, 24))
ax.set_ylabel("Part de cas graves (%)")
ax.set_title("Graphique 4 : Part de cas graves selon l'heure de l'accident")
plt.savefig(FIGURES_DIR / "04_gravite_par_heure.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(7, 4))
catu_rate = df_feat.groupby("catu")["grave"].mean().reset_index()
sns.barplot(data=catu_rate, x="catu", y=catu_rate["grave"] * 100, color="#55A868", ax=ax)
ax.set_ylabel("Part de cas graves (%)")
ax.set_title("Graphique 5 : Taux de blessures graves par catégorie d'usager (catu)")
plt.savefig(FIGURES_DIR / "05_gravite_par_catu.png", bbox_inches="tight", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 4))
vma_sub = df_feat[df_feat["vma"].isin([30, 50, 70, 80, 90, 110, 130])]
vma_rate = vma_sub.groupby("vma")["grave"].mean().reset_index()
sns.barplot(data=vma_rate, x="vma", y=vma_rate["grave"] * 100, color="#8172B3", ax=ax)
ax.set_ylabel("Part de cas graves (%)")
ax.set_title("Graphique 6 : Part de cas graves selon la vitesse maximale autorisée (VMA)")
plt.savefig(FIGURES_DIR / "06_gravite_par_vma.png", bbox_inches="tight", dpi=150)
plt.close()

print("Les 6 graphiques d'exploration ont été générés dans reports/figures/.")
