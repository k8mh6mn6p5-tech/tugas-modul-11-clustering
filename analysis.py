"""Analisis Modul 11 — Clustering K-Means (Mall_Customers + Spotify)."""

import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "output")
os.makedirs(OUT, exist_ok=True)

sns.set_style("darkgrid")

res = {}

# =====================================================================
# PRAKTIK — Mall_Customers.csv
# =====================================================================
mall = pd.read_csv(os.path.join(BASE, "Mall_Customers.csv"))
res["mall"] = {
    "shape": list(mall.shape),
    "columns": list(mall.columns),
    "dtypes": {c: str(t) for c, t in mall.dtypes.items()},
    "head": mall.head().to_dict(orient="records"),
    "describe": mall.describe().round(4).to_dict(),
    "nulls": int(mall.isnull().sum().sum()),
    "duplicates": int(mall.duplicated().sum()),
    "genre_counts": {k: int(v) for k, v in mall["Genre"].value_counts().items()},
}

# Langkah 5 — filter dua fitur
X = mall.filter(["Annual Income (k$)", "Spending Score (1-100)"], axis=1)
res["mall"]["x_shape"] = list(X.shape)

# Langkah 6 — elbow method (k = 1..14)
wcss = []
for i in range(1, 15):
    kmeans = KMeans(n_clusters=i, init="k-means++", max_iter=300,
                    n_init=10, random_state=0)
    kmeans.fit(X)
    wcss.append(float(kmeans.inertia_))
res["mall"]["wcss"] = [round(v, 4) for v in wcss]

plt.figure(figsize=(7.2, 4.8))
plt.plot(range(1, 15), wcss)
plt.title("The elbow method")
plt.xlabel("Number of clusters")
plt.ylabel("WCSS")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_mall_elbow.png"), dpi=150)
plt.close()

# Langkah 7 — sebaran data mentah
plt.figure(figsize=(7.6, 5.4))
sns.scatterplot(data=X, x="Annual Income (k$)", y="Spending Score (1-100)",
                c=["green"])
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_mall_scatter.png"), dpi=150)
plt.close()

# Langkah 8 — K-Means 5 cluster.
# Modul memakai KMeans(n_clusters=5); pada scikit-learn 1.9 default
# n_init='auto' hanya satu inisialisasi sehingga bisa terjebak local
# optimum. n_init=10 dan random_state=0 dipakai agar hasil sesuai
# keluaran modul (inersia 44.448,455) dan dapat direproduksi.
model = KMeans(n_clusters=5, n_init=10, random_state=0)
model.fit(X)
centers = model.cluster_centers_
labels = model.labels_
res["mall"]["centers"] = centers.round(6).tolist()
res["mall"]["cluster_sizes"] = {
    int(k): int(v) for k, v in pd.Series(labels).value_counts().sort_index().items()
}
res["mall"]["inertia"] = round(float(model.inertia_), 4)
res["mall"]["elbow_values"] = {
    str(i + 1): round(float(v), 2) for i, v in enumerate(wcss)
}

# Langkah 10 — visualisasi cluster dan centroid
plt.figure(figsize=(7.6, 5.4))
sns.scatterplot(data=X, x="Annual Income (k$)", y="Spending Score (1-100)",
                c=model.labels_, cmap="rainbow")
sns.scatterplot(x=model.cluster_centers_[:, 0],
                y=model.cluster_centers_[:, 1], c=["black"])
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_mall_clusters.png"), dpi=150)
plt.close()

# =====================================================================
# TUGAS — spotify_data.csv
# =====================================================================
spotify = pd.read_csv(os.path.join(BASE, "spotify_data.csv"))
res["spotify"] = {
    "shape": list(spotify.shape),
    "columns": list(spotify.columns),
    "dtypes": {c: str(t) for c, t in spotify.dtypes.items()},
    "nulls": int(spotify.isnull().sum().sum()),
    "duplicates": int(spotify.duplicated().sum()),
    "target_counts": {int(k): int(v) for k, v in spotify["target"].value_counts().items()},
    "describe": spotify.describe().round(4).to_dict(),
}

# 14 kolom numerik: seluruh atribut audio + target
feature_cols = [
    "acousticness", "danceability", "duration_ms", "energy",
    "instrumentalness", "key", "liveness", "loudness", "mode",
    "speechiness", "tempo", "time_signature", "valence", "target",
]
res["spotify"]["feature_cols"] = feature_cols
res["spotify"]["feature_shape"] = list(spotify[feature_cols].shape)
res["spotify"]["feature_numeric_duplicates"] = int(
    spotify[feature_cols].duplicated().sum()
)

scaler = StandardScaler()
Xs = scaler.fit_transform(spotify[feature_cols])
res["spotify"]["scaler_mean"] = [round(float(v), 4) for v in scaler.mean_]
res["spotify"]["scaler_scale"] = [round(float(v), 4) for v in scaler.scale_]

# Elbow method pada 14 fitur terstandardisasi
wcss_s = []
for i in range(1, 15):
    kmeans = KMeans(n_clusters=i, init="k-means++", max_iter=300,
                    n_init=10, random_state=0)
    kmeans.fit(Xs)
    wcss_s.append(float(kmeans.inertia_))
res["spotify"]["wcss"] = [round(v, 4) for v in wcss_s]
res["spotify"]["elbow_values"] = {
    str(i + 1): round(float(v), 2) for i, v in enumerate(wcss_s)
}

plt.figure(figsize=(7.6, 4.8))
plt.plot(range(1, 15), wcss_s)
plt.title("The elbow method")
plt.xlabel("Number of clusters")
plt.ylabel("WCSS")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_spotify_elbow.png"), dpi=150)
plt.close()

# K-Means 5 cluster pada 14 fitur terstandardisasi
model_s = KMeans(n_clusters=5, init="k-means++", max_iter=300,
                 n_init=10, random_state=0)
model_s.fit(Xs)
labels_s = model_s.labels_
res["spotify"]["centers_scaled"] = model_s.cluster_centers_.round(6).tolist()
res["spotify"]["inertia"] = round(float(model_s.inertia_), 4)
res["spotify"]["cluster_sizes"] = {
    int(k): int(v) for k, v in pd.Series(labels_s).value_counts().sort_index().items()
}

tmp = spotify.copy()
tmp["cluster"] = labels_s
profile = tmp.groupby("cluster")[feature_cols].mean()
profile["count"] = tmp.groupby("cluster").size()
profile["target_rate"] = tmp.groupby("cluster")["target"].mean()
res["spotify"]["profiles"] = {
    str(int(idx)): {k: (int(v) if k == "count" else round(float(v), 4))
                    for k, v in row.items()}
    for idx, row in profile.iterrows()
}

# Contoh lagu terdekat dengan centroid tiap cluster (3 lagu)
nearest = {}
for c in range(5):
    idxs = np.where(labels_s == c)[0]
    dist = ((Xs[idxs] - model_s.cluster_centers_[c]) ** 2).sum(axis=1)
    order = idxs[np.argsort(dist)[:3]]
    nearest[str(c)] = [
        {"title": str(spotify.loc[i, "song_title"]),
         "artist": str(spotify.loc[i, "artist"])}
        for i in order
    ]
res["spotify"]["nearest_songs"] = nearest

# PCA 3 komponen untuk visualisasi 3D
pca = PCA(n_components=3, random_state=0)
pcs = pca.fit_transform(Xs)
centers_pca = pca.transform(model_s.cluster_centers_)
res["spotify"]["pca_explained"] = [round(float(v), 4) for v in pca.explained_variance_ratio_]
res["spotify"]["pca_loadings"] = {
    col: [round(float(v), 4) for v in row]
    for col, row in zip(feature_cols, pca.components_.T)
}

fig = plt.figure(figsize=(8.4, 6.4))
ax = fig.add_subplot(111, projection="3d")
ax.scatter(pcs[:, 0], pcs[:, 1], pcs[:, 2], c=labels_s, cmap="rainbow",
           s=8, alpha=0.55)
ax.scatter(centers_pca[:, 0], centers_pca[:, 1], centers_pca[:, 2],
           marker="X", s=150, c="black", edgecolors="white",
           linewidths=0.8, label="Centroid")
ax.set_xlabel("PC1 ({:.1f}%)".format(pca.explained_variance_ratio_[0] * 100))
ax.set_ylabel("PC2 ({:.1f}%)".format(pca.explained_variance_ratio_[1] * 100))
ax.set_zlabel("PC3 ({:.1f}%)".format(pca.explained_variance_ratio_[2] * 100))
ax.set_title("Visualisasi 3D cluster Spotify (PCA 3 komponen)")
ax.view_init(elev=20, azim=45)
ax.legend(loc="upper right")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_spotify_3d_pca.png"), dpi=150)
plt.close()

# Visualisasi 3D langsung pada tiga fitur mood
mood_cols = ["danceability", "energy", "valence"]
mood_centers = tmp.groupby("cluster")[mood_cols].mean()
fig = plt.figure(figsize=(8.4, 6.4))
ax = fig.add_subplot(111, projection="3d")
ax.scatter(spotify["danceability"], spotify["energy"], spotify["valence"],
           c=labels_s, cmap="rainbow", s=8, alpha=0.55)
ax.scatter(mood_centers["danceability"], mood_centers["energy"],
           mood_centers["valence"], marker="X", s=150, c="black",
           edgecolors="white", linewidths=0.8, label="Centroid cluster")
ax.set_xlabel("danceability")
ax.set_ylabel("energy")
ax.set_zlabel("valence")
ax.set_title("Visualisasi 3D cluster Spotify pada ruang mood")
ax.view_init(elev=20, azim=45)
ax.legend(loc="upper right")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_spotify_3d_mood.png"), dpi=150)
plt.close()

# ----------------------------------------------------------------
# Pemeriksaan tambahan: 13 fitur audio tanpa target
# ----------------------------------------------------------------
audio_cols = [c for c in feature_cols if c != "target"]
Xa = StandardScaler().fit_transform(spotify[audio_cols])
model_a = KMeans(n_clusters=5, init="k-means++", max_iter=300,
                 n_init=10, random_state=0)
model_a.fit(Xa)
lab_a = model_a.labels_
tmp_a = spotify.copy()
tmp_a["cluster"] = lab_a
prof_a = tmp_a.groupby("cluster")[audio_cols].mean()
prof_a["count"] = tmp_a.groupby("cluster").size()
res["spotify"]["audio_only"] = {
    "inertia": round(float(model_a.inertia_), 4),
    "sizes": {int(k): int(v) for k, v in pd.Series(lab_a).value_counts().sort_index().items()},
    "profiles": {
        str(int(idx)): {k: (int(v) if k == "count" else round(float(v), 4))
                        for k, v in row.items()}
        for idx, row in prof_a.iterrows()
    },
}

with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(res, f, indent=2)

print("Mall shape:", res["mall"]["shape"])
print("Mall WCSS:", res["mall"]["elbow_values"])
print("Mall centers:\n", np.round(centers, 4))
print("Mall cluster sizes:", res["mall"]["cluster_sizes"])
print("Mall inertia:", res["mall"]["inertia"])
print("\nSpotify shape:", res["spotify"]["shape"])
print("Spotify features:", res["spotify"]["feature_shape"])
print("Spotify WCSS:", res["spotify"]["elbow_values"])
print("Spotify cluster sizes:", res["spotify"]["cluster_sizes"])
print("Spotify inertia (scaled 14):", res["spotify"]["inertia"])
print("Spotify PCA variance:", res["spotify"]["pca_explained"])
print("\nProfiles (raw means):")
print(profile.round(3).T.to_string())
print("\nAudio-only cluster sizes:", res["spotify"]["audio_only"]["sizes"])
print(tmp_a.groupby("cluster")[audio_cols].mean().round(3).T.to_string())
print("\nFigures saved in", OUT)
