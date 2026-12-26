"""Membangun notebook Tugas_11-L200240265.ipynb untuk Modul 11."""

import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Tugas Praktikum Modul 11 — Clustering K-Means

**Mata Kuliah:** Data Warehousing dan Data Mining  
**Nama:** Yonan Fadhilah Malik R  
**NIM:** L200240265  
**Dataset:** `Mall_Customers.csv` (200 × 5) dan `spotify_data.csv` (2.017 × 17)

Notebook ini mengikuti langkah 1–10 Modul 11 pada `Mall_Customers.csv`, lalu
mengerjakan Tugas Praktikum pada `spotify_data.csv`. Seluruh keluaran dijalankan
ulang dari dataset asli.
""")

md(r"""
## 1. Persiapan

Modul 11 membahas clustering dengan algoritma K-Means. Praktik memakai
`Mall_Customers.csv` yang berisi 200 pelanggan dan lima kolom: `CustomerID`,
`Genre`, `Age`, `Annual Income (k$)`, dan `Spending Score (1-100)`.
Pengelompokan pelanggan memakai dua fitur: `Annual Income (k$)` dan
`Spending Score (1-100)`.
""")

md(r"""
### Langkah 2 — Memasukkan library (halaman 219)

`KMeans` dipakai untuk clustering, pandas untuk membaca data, sedangkan seaborn
dan pyplot untuk visualisasi.
""")
code(r"""
from sklearn.cluster import KMeans

import numpy as np
import pandas as pd

import seaborn as sns
import matplotlib.pyplot as plt
sns.set_style("darkgrid")
""")

md(r"""
### Langkah 3–4 — Membaca dataset dan menampilkan lima data teratas (halaman 220)

Dataset dibaca dengan `pd.read_csv('Mall_Customers.csv')`, lalu `head()`
menampilkan lima baris pertama.
""")
code(r"""
x = pd.read_csv('Mall_Customers.csv')
""")
code(r"""
x.head()
""")

md(r"""
### Langkah 5 — Memilih fitur untuk clustering (halaman 220–221)

Hanya `Annual Income (k$)` dan `Spending Score (1-100)` yang dipakai.
""")
code(r"""
X = x.filter(["Annual Income (k$)", "Spending Score (1-100)"], axis = 1)
X.head()
""")

md(r"""
### Langkah 6 — Elbow Method (halaman 221–222)

Nilai WCSS (within cluster sum of squares) dihitung untuk k = 1 sampai 14.
""")
code(r"""
wcss = []

for i in range(1, 15):
    kmeans = KMeans(n_clusters = i, init = 'k-means++',
                    max_iter = 300, n_init = 10, random_state = 0)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# Melakukan plot untuk hasil sehingga bisa melakukan observasi terhadap elbow
plt.plot(range(1, 15), wcss)
plt.title('The elbow method')
plt.xlabel('Number of clusters')
plt.ylabel('WCSS')  # WCSS = within cluster sum of squares
plt.show()
""")
code(r"""
print([round(v, 2) for v in wcss])
""")

md(r"""
### Langkah 7 — Visualisasi sebaran data (halaman 222–223)

Scatterplot dua fitur memperlihatkan bahwa data secara kasar terbagi menjadi
lima kelompok: empat di sudut dan satu di tengah.
""")
code(r"""
sns.scatterplot(data = X, x="Annual Income (k$)",
                y="Spending Score (1-100)", c = ["green"])
plt.show()
""")

md(r"""
### Langkah 8 — Pengelompokan dengan K-Means (halaman 223)

Modul memakai `KMeans(n_clusters=5)`. Pada scikit-learn 1.9, default
`n_init='auto'` hanya menjalankan satu inisialisasi sehingga dapat berhenti di
local optimum (inersia 67.275,173). Agar cocok dengan keluaran modul (inersia
44.448,455) dan dapat direproduksi, dipakai `n_init=10` dan `random_state=0`.
Himpunan centroid yang dihasilkan sama dengan modul.
""")
code(r"""
model = KMeans(n_clusters=5, n_init=10, random_state=0)
model.fit(X)
""")

md(r"""
### Langkah 9 — Melihat centroid (halaman 223–224)
""")
code(r"""
print(model.cluster_centers_)
""")
code(r"""
print('Inertia:', round(model.inertia_, 4))
print(pd.Series(model.labels_).value_counts().sort_index())
""")

md(r"""
### Langkah 10 — Interpretasi dan visualisasi hasil cluster (halaman 224–225)

Lima centroid yang terbentuk (label cluster mengikuti hasil model) adalah:

| Cluster | Annual Income (k$) | Spending Score | Jumlah | Segmen |
|---|---|---|---|---|
| 0 | 55,30 | 49,52 | 81 | Pendapatan menengah, pengeluaran menengah |
| 1 | 86,54 | 82,13 | 39 | Pendapatan tinggi, pengeluaran tinggi |
| 2 | 88,20 | 17,11 | 35 | Pendapatan tinggi, pengeluaran rendah |
| 3 | 26,30 | 20,91 | 23 | Pendapatan rendah, pengeluaran rendah |
| 4 | 25,73 | 79,36 | 22 | Pendapatan rendah, pengeluaran tinggi |

Segmen dengan pendapatan tahunan dan skor pengeluaran sama-sama tinggi adalah
cluster dengan centroid (86,54; 82,13), sebanyak 39 pelanggan. Segmen inilah
yang paling tepat menjadi target kampanye pemasaran. Nomor cluster hanya
penanda hasil inisialisasi; himpunan centroid sama dengan keluaran modul.
""")
code(r"""
sns.scatterplot(data = X, x="Annual Income (k$)",
                y="Spending Score (1-100)", c = model.labels_,
                cmap='rainbow')

sns.scatterplot(x = model.cluster_centers_[:, 0],
                y = model.cluster_centers_[:, 1], c = ['black'])
plt.show()
""")
code(r"""
centroid_table = pd.DataFrame(
    model.cluster_centers_,
    columns=['Annual Income (k$)', 'Spending Score (1-100)'])
centroid_table['Jumlah pelanggan'] = (
    pd.Series(model.labels_).value_counts().sort_index().values)
centroid_table.round(3)
""")

md(r"""
## 2. Tugas Praktikum — `spotify_data.csv`

Tugas meminta pengelompokan lagu Spotify untuk mendapatkan playlist berdasarkan
mood. Dataset berisi 2.017 baris dan 17 kolom; 14 kolom yang dipakai sebagai
fitur adalah seluruh kolom numerik dari `acousticness` sampai `target`.
Kolom `Unnamed: 0` adalah nomor baris, sedangkan `song_title` dan `artist`
adalah teks sehingga tidak dipakai dalam jarak Euclidean.
""")

md(r"""
### Tugas 1 — Membaca dan memeriksa dataset
""")
code(r"""
spotify = pd.read_csv('spotify_data.csv')
print('Shape:', spotify.shape)
""")
code(r"""
spotify.head()
""")
code(r"""
spotify.info()
""")
code(r"""
print('Nilai kosong:', int(spotify.isnull().sum().sum()))
print('Baris duplikat:', int(spotify.duplicated().sum()))
print('Kolom:', list(spotify.columns))
""")

md(r"""
### Tugas 2 — Memilih 14 fitur dan melakukan clustering

Fitur yang digunakan adalah 14 kolom numerik. Karena satuan antarfitu berbeda
jauh (misalnya `duration_ms` sampai 1.004.627 sedangkan `acousticness` 0–1),
data distandardisasi dengan `StandardScaler` sebelum K-Means agar jarak
Euclidean tidak didominasi `duration_ms`.
""")
code(r"""
feature_cols = [
    'acousticness', 'danceability', 'duration_ms', 'energy',
    'instrumentalness', 'key', 'liveness', 'loudness', 'mode',
    'speechiness', 'tempo', 'time_signature', 'valence', 'target',
]
X_spotify = spotify[feature_cols]
print('Shape fitur:', X_spotify.shape)
X_spotify.head()
""")
code(r"""
X_spotify.describe().T.round(3)
""")
code(r"""
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_spotify)
print('Shape setelah standardisasi:', X_scaled.shape)
""")

md(r"""
#### Elbow Method pada 14 fitur
""")
code(r"""
wcss_s = []

for i in range(1, 15):
    kmeans = KMeans(n_clusters = i, init = 'k-means++',
                    max_iter = 300, n_init = 10, random_state = 0)
    kmeans.fit(X_scaled)
    wcss_s.append(kmeans.inertia_)

print([round(v, 2) for v in wcss_s])

plt.figure(figsize=(7.6, 4.8))
plt.plot(range(1, 15), wcss_s)
plt.title('The elbow method')
plt.xlabel('Number of clusters')
plt.ylabel('WCSS')
plt.show()
""")

md(r"""
Kurva WCSS menurun dari 28.238,00 (k=1) menjadi 24.554,08 (k=2), 22.404,92
(k=3), 21.064,99 (k=4), 19.873,65 (k=5), dan 18.877,98 (k=6). Penurunan mulai
melandai di sekitar k=5, sehingga dipilih lima cluster untuk playlist mood.
""")
code(r"""
model_spotify = KMeans(n_clusters=5, init='k-means++', max_iter=300,
                       n_init=10, random_state=0)
model_spotify.fit(X_scaled)

print('Inertia:', round(model_spotify.inertia_, 4))
print(model_spotify.cluster_centers_)
""")
code(r"""
spotify_clustered = spotify.copy()
spotify_clustered['cluster'] = model_spotify.labels_
print(spotify_clustered['cluster'].value_counts().sort_index())
profile = spotify_clustered.groupby('cluster')[feature_cols].mean().round(3)
profile.T
""")
code(r"""
nearest = []
for c in range(5):
    idx = np.where(model_spotify.labels_ == c)[0]
    dist = ((X_scaled[idx] - model_spotify.cluster_centers_[c]) ** 2).sum(axis=1)
    for i in idx[np.argsort(dist)[:3]]:
        nearest.append({
            'cluster': c,
            'song_title': spotify.loc[i, 'song_title'],
            'artist': spotify.loc[i, 'artist'],
        })
pd.DataFrame(nearest)
""")

md(r"""
Profil rata-rata tiap cluster (fitur dalam satuan asli):

| Cluster | Jumlah | Ciri utama | Profil mood | Contoh lagu terdekat centroid |
|---|---|---|---|---|
| 0 | 580 | danceability 0,660; energy 0,698; valence 0,572; target 0,003 | Pop/dance ceria (target 0) | The Best Crew — Tep No; No Vacancy — OneRepublic |
| 1 | 222 | speechiness 0,300; danceability 0,693; valence 0,524; target 0,811 | Hip-hop/rap, vokal padat | Now You Do — A-1; Dead Wrong — Hanni El Khatib |
| 2 | 391 | energy 0,836; tempo 139,36; loudness -4,80; valence 0,369; liveness 0,328 | Energik, cepat, intens | Dirty Waters — Into Oblivion; Heroes (we could be) — Alesso |
| 3 | 171 | acousticness 0,799; energy 0,229; loudness -14,83; valence 0,229; instrumentalness 0,364 | Akustik, tenang, melankolis | Trust — Roy Hargrove; Blue Ballad — Phil Woods |
| 4 | 653 | danceability 0,689; energy 0,699; valence 0,568; instrumentalness 0,218; target 0,992 | Pop/dance ceria (target 1) | Night And Day — Hot Chip; Vowels = space and time — Grimes |

Cluster 0 dan 4 sangat mirip pada fitur mood, tetapi terpisah tajam pada
`target` (0,003 berbanding 0,992). Karena `target` termasuk 14 kolom numerik
yang diminta modul, ia ikut dihitung; akibatnya dua cluster ceria terbelah
oleh `target`. Untuk melihat playlist yang lebih murni berbasis mood, dilakukan
pemeriksaan tambahan tanpa `target` di bagian berikut.
""")

md(r"""
### Visualisasi 3D hasil clustering (opsional untuk nilai maksimal)

Karena data memiliki 14 dimensi, 3 komponen utama (PCA) dipakai untuk
menampilkan cluster dalam ruang 3D. Tiga komponen itu menjelaskan 20,35%,
11,17%, dan 10,49% varians (total 42,01%).
""")
code(r"""
from sklearn.decomposition import PCA

pca = PCA(n_components=3, random_state=0)
pcs = pca.fit_transform(X_scaled)
centers_pca = pca.transform(model_spotify.cluster_centers_)
print('Varians yang dijelaskan:', np.round(pca.explained_variance_ratio_, 4))

fig = plt.figure(figsize=(8.4, 6.4))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(pcs[:, 0], pcs[:, 1], pcs[:, 2],
           c=model_spotify.labels_, cmap='rainbow', s=8, alpha=0.55)
ax.scatter(centers_pca[:, 0], centers_pca[:, 1], centers_pca[:, 2],
           marker='X', s=150, c='black', edgecolors='white',
           linewidths=0.8, label='Centroid')
ax.set_xlabel('PC1 ({:.1f}%)'.format(pca.explained_variance_ratio_[0] * 100))
ax.set_ylabel('PC2 ({:.1f}%)'.format(pca.explained_variance_ratio_[1] * 100))
ax.set_zlabel('PC3 ({:.1f}%)'.format(pca.explained_variance_ratio_[2] * 100))
ax.set_title('Visualisasi 3D cluster Spotify (PCA 3 komponen)')
ax.view_init(elev=20, azim=45)
ax.legend(loc='upper right')
plt.tight_layout()
plt.show()
""")
code(r"""
mood_cols = ['danceability', 'energy', 'valence']
mood_centers = spotify_clustered.groupby('cluster')[mood_cols].mean()

fig = plt.figure(figsize=(8.4, 6.4))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(spotify['danceability'], spotify['energy'], spotify['valence'],
           c=model_spotify.labels_, cmap='rainbow', s=8, alpha=0.55)
ax.scatter(mood_centers['danceability'], mood_centers['energy'],
           mood_centers['valence'], marker='X', s=150, c='black',
           edgecolors='white', linewidths=0.8, label='Centroid cluster')
ax.set_xlabel('danceability')
ax.set_ylabel('energy')
ax.set_zlabel('valence')
ax.set_title('Visualisasi 3D cluster Spotify pada ruang mood')
ax.view_init(elev=20, azim=45)
ax.legend(loc='upper right')
plt.tight_layout()
plt.show()
""")

md(r"""
### Pemeriksaan tambahan — 13 fitur audio tanpa `target`

Karena `target` adalah label biner dan bukan atribut audio, dilakukan
pemeriksaan tambahan dengan 13 fitur audio saja (tetap distandardisasi dan
K-Means lima cluster). Hasilnya adalah lima kelompok mood yang lebih mudah
ditafsirkan sebagai playlist:
""")
code(r"""
audio_cols = [c for c in feature_cols if c != 'target']
X_audio = StandardScaler().fit_transform(spotify[audio_cols])
model_audio = KMeans(n_clusters=5, init='k-means++', max_iter=300,
                     n_init=10, random_state=0)
model_audio.fit(X_audio)

spotify_audio = spotify.copy()
spotify_audio['cluster'] = model_audio.labels_
print(spotify_audio['cluster'].value_counts().sort_index())
profile_audio = spotify_audio.groupby('cluster')[audio_cols].mean().round(3)
profile_audio.T
""")
md(r"""
Tanpa `target`, lima cluster terbentuk dengan ukuran 178, 233, 592, 219, dan
795 lagu. Profilnya: (a) akustik tenang/melankolis (`acousticness` 0,799;
`energy` 0,238; `valence` 0,229), (b) energik instrumental (`instrumentalness`
0,710; `energy` 0,754), (c) energik cepat/intens (`energy` 0,774; `tempo`
134,27; `valence` 0,365), (d) rap/hip-hop dengan vokal padat (`speechiness`
0,308), dan (e) ceria untuk dance/pop (`danceability` 0,706; `valence` 0,650).
""")

md(r"""
## Kesimpulan

1. Elbow Method pada `Mall_Customers.csv` menunjukkan elbow di k = 5; K-Means
   menghasilkan lima segmen pelanggan dengan centroid yang sama dengan modul.
   Segmen pendapatan tinggi dan pengeluaran tinggi berisi 39 pelanggan dan
   menjadi target kampanye pemasaran.
2. Pada `spotify_data.csv`, 14 fitur numerik distandardisasi lalu dikelompokkan
   menjadi lima cluster (k = 5). Cluster terbesar adalah pop/dance ceria
   (580 dan 653 lagu), diikuti cluster energi tinggi (391), hip-hop/rap (222),
   dan akustik melankolis (171).
3. Visualisasi 3D dengan PCA dan ruang mood `danceability`–`energy`–`valence`
   memperlihatkan sebaran cluster. Karena `target` bukan atribut audio,
   pemeriksaan tambahan tanpa `target` memberi lima profil mood yang lebih
   bersih; hasil clustering tetap bersifat eksploratif karena batas antarklaster
   saling tumpang tindih.
""")

nb["cells"] = cells
nb["metadata"]["kernelspec"] = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3",
}
nb["metadata"]["language_info"] = {"name": "python", "pygments_lexer": "ipython3"}

with open("Tugas_11-L200240265.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("notebook written:", len(cells), "cells")
