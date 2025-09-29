

# Mini Project: EDA on Students Performance (local CSV)
# -----------------------------------------------------
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# === 0) Chargement ===
url = "/home/learner/statistics/Statistics/01-FoundationsOfStatistics/StudentsPerformance.csv"
students_df = pd.read_csv(url)

print("✅ Dataset loaded from:", url)
print("Shape:", students_df.shape)
print("\n--- Head ---")
print(students_df.head())

# === 1) Inspection : types & NA ===
print("\n--- Info (types & non-null) ---")
print(students_df.info())

print("\n--- Missing values per column ---")
print(students_df.isna().sum())

# Détection colonnes numériques / catégorielles
num_cols = students_df.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = students_df.select_dtypes(exclude=[np.number]).columns.tolist()
print("\nNumeric columns:", num_cols)
print("Categorical columns:", cat_cols)

# === 2) Gestion des données manquantes ===
# (Le dataset Kaggle n'a généralement pas de NA, mais on rend le code robuste.)
df = students_df.copy()
impute_notes = []

# Num -> médiane ; Cat -> mode
for c in num_cols:
    if df[c].isna().any():
        med = df[c].median()
        df[c] = df[c].fillna(med)
        impute_notes.append(f"{c}: median={med}")

for c in cat_cols:
    if df[c].isna().any():
        mode_vals = df[c].mode(dropna=True)
        if not mode_vals.empty:
            m = mode_vals.iloc[0]
            df[c] = df[c].fillna(m)
            impute_notes.append(f"{c}: mode='{m}'")

print("\nImputations:", impute_notes if impute_notes else "No missing values found.")

# === 3) Statistiques descriptives ===
def desc_stats(series: pd.Series) -> pd.Series:
    s = series.dropna()
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    mode_val = s.mode().iloc[0] if not s.mode().empty else np.nan
    return pd.Series({
        "count": s.count(),
        "mean": s.mean(),
        "median": s.median(),
        "mode": mode_val,
        "min": s.min(),
        "max": s.max(),
        "range": s.max() - s.min(),
        "IQR": iqr,
        "std (sample)": s.std(ddof=1),
        "var (sample)": s.var(ddof=1),
        "var (population)": s.var(ddof=0),
    })

desc_table = pd.DataFrame({c: desc_stats(df[c]) for c in num_cols}).T.round(3)
print("\n--- Descriptive statistics (numeric) ---")
print(desc_table)

# === 4) Outliers : IQR & Z-score ===
def outliers_iqr(series: pd.Series, factor=1.5):
    s = series.dropna()
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - factor*iqr, q3 + factor*iqr
    mask = (series < low) | (series > high)
    return mask, low, high

def outliers_z(series: pd.Series, thr=3.0):
    s = series.dropna()
    if s.std(ddof=1) == 0:
        return pd.Series(False, index=series.index), thr
    z = (series - s.mean()) / s.std(ddof=1)
    return z.abs() > thr, thr

print("\n--- Outliers counts ---")
for c in num_cols:
    iqr_mask, lo, hi = outliers_iqr(df[c], factor=1.5)
    z_mask, thr = outliers_z(df[c], thr=3.0)
    print(f"{c}: IQR(1.5×)={iqr_mask.sum()} (bounds {lo:.2f}..{hi:.2f}) | Z>|{thr}|={z_mask.sum()}")

# === 5) Visualisations (matplotlib) ===
# Astuce: si tu exécutes dans un script .py, les fenêtres s'ouvriront.
# Dans un notebook, ajoute: %matplotlib inline (en début de notebook).

# Histograms
for c in num_cols:
    plt.figure(figsize=(7,4))
    plt.hist(df[c].dropna(), bins=20)
    plt.title(f"Histogram - {c}")
    plt.xlabel(c); plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

# Boxplots
for c in num_cols:
    plt.figure(figsize=(6,3.8))
    plt.boxplot(df[c].dropna(), vert=False)
    plt.title(f"Boxplot - {c}")
    plt.xlabel(c)
    plt.tight_layout()
    plt.show()

# Scatter plots entre scores (si présents)
score_cols = [c for c in ["math score", "reading score", "writing score"] if c in df.columns]
if len(score_cols) >= 2:
    for i in range(len(score_cols)):
        for j in range(i+1, len(score_cols)):
            x, y = score_cols[i], score_cols[j]
            plt.figure(figsize=(7,5))
            plt.scatter(df[x], df[y], alpha=0.7)
            plt.title(f"Scatter - {x} vs {y}")
            plt.xlabel(x); plt.ylabel(y)
            plt.tight_layout()
            plt.show()

# Scatter différencié par une catégorie (ex: gender), si dispo
if "gender" in df.columns and len(score_cols) >= 2:
    x, y = score_cols[0], score_cols[1]
    plt.figure(figsize=(7,5))
    for g in df["gender"].dropna().unique():
        sub = df[df["gender"] == g]
        plt.scatter(sub[x], sub[y], alpha=0.7, label=str(g))
    plt.title(f"Scatter - {x} vs {y} by gender")
    plt.xlabel(x); plt.ylabel(y)
    plt.legend()
    plt.tight_layout()
    plt.show()

# === 6) (Optionnel) Corrélation ===
if len(num_cols) > 0:
    corr = df[num_cols].corr()
    print("\n--- Correlation matrix (numeric) ---")
    print(corr.round(3))

# === 7) Sauvegarde dataset nettoyé ===
out_path = Path(url).with_name("students_performance_clean.csv")
df.to_csv(out_path, index=False)
print(f"\n💾 Cleaned dataset saved to: {out_path}")
