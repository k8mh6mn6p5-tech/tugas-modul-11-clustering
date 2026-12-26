"""Menyusun laporan Modul 11 (Clustering K-Means) mengikuti format Modul 10."""

import json
import os

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

BASE = "/Users/yonan/Downloads/Tugas_Modul_11"
OUT = "/Users/yonan/Downloads/F_L200240265Yonan Fadhilah Malik R_Modul11.docx"

with open(os.path.join(BASE, "output", "results.json")) as f:
    R = json.load(f)
mall = R["mall"]
spot = R["spotify"]

doc = Document()

# ---------------------------------------------------------------- page setup
sec = doc.sections[0]
sec.page_width = Inches(8.5)
sec.page_height = Inches(11)
sec.left_margin = Inches(1)
sec.right_margin = Inches(1)
sec.top_margin = Inches(1)
sec.bottom_margin = Inches(1)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.get_or_add_rPr().get_or_add_rFonts().set(
    qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


# ---------------------------------------------------------------- helpers
def idn(v, nd=2):
    s = f"{float(v):,.{nd}f}"
    return s.translate(str.maketrans(",.", ".,"))


def statfmt(v):
    v = float(v)
    if abs(v) >= 1000:
        return idn(v, 1)
    if abs(v) >= 10:
        return idn(v, 2)
    return idn(v, 3)


def set_run_font(run, name="Times New Roman", size=12, bold=None):
    run.font.name = name
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    rpr = run._element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), name)


def heading(text, size=12, before=14, after=6, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, size=size, bold=True)
    return p


def body(text="", bold_lead=None, after=6, before=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if bold_lead:
        r = p.add_run(bold_lead)
        set_run_font(r, bold=True)
    if text:
        r = p.add_run(text)
        set_run_font(r)
    return p


def numbered(num, text, bold_lead=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.32)
    p.paragraph_format.first_line_indent = Inches(-0.32)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.32))
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(f"{num}.\t")
    set_run_font(r)
    if bold_lead:
        r = p.add_run(bold_lead)
        set_run_font(r, bold=True)
    r = p.add_run(text)
    set_run_font(r)
    return p


def code(lines):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F1F3F4")
    pPr.insert(0, shd)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.keep_together = True
    p.paragraph_format.left_indent = Inches(0.04)
    p.paragraph_format.right_indent = Inches(0.04)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("\n".join(lines))
    set_run_font(r, name="Courier New", size=9.5)
    return p


def caption(text, before=4, after=12, keep=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.keep_with_next = keep
    r = p.add_run(text)
    set_run_font(r, size=10)
    return p


def figure(name, width_in, cap):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    t.allow_autofit = False
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "auto")
        borders.append(el)
    tblPr.append(borders)
    mar = OxmlElement("w:tblCellMar")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:w"), "0")
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)

    row = t.rows[0]
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    cell = row.cells[0]
    cell.width = Inches(6.5)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(os.path.join(BASE, "output", name), width=Inches(width_in))

    c = cell.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_before = Pt(0)
    c.paragraph_format.space_after = Pt(4)
    c.paragraph_format.line_spacing = 1.0
    r = c.add_run(cap)
    set_run_font(r, size=10)

    t.columns[0].width = Inches(6.5)
    gap = doc.add_paragraph()
    gap.paragraph_format.space_before = Pt(0)
    gap.paragraph_format.space_after = Pt(6)
    gap.paragraph_format.line_spacing = Pt(6)


def _cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, size=9):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(str(text))
    set_run_font(r, size=size, bold=bold)


def table(headers, rows, widths, aligns=None, size=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    t.allow_autofit = False

    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    trPr.append(OxmlElement("w:tblHeader"))

    for i, h in enumerate(headers):
        _cell_text(t.rows[0].cells[i], h, bold=True,
                   align=WD_ALIGN_PARAGRAPH.CENTER, size=size)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            al = aligns[i] if aligns else (WD_ALIGN_PARAGRAPH.CENTER if i else WD_ALIGN_PARAGRAPH.LEFT)
            _cell_text(cells[i], val, align=al, size=size)
    for row in t.rows[1:]:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows[:-1]:
        for cell in row.cells:
            for par in cell.paragraphs:
                par.paragraph_format.keep_with_next = True
    gap = doc.add_paragraph()
    gap.paragraph_format.space_before = Pt(0)
    gap.paragraph_format.space_after = Pt(0)
    gap.paragraph_format.line_spacing = Pt(6)
    return t


def identity_table():
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    t.allow_autofit = False
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "12")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tblPr.append(borders)

    left, right = t.rows[0].cells
    left.width = Inches(4.3)
    right.width = Inches(1.7)

    def item(label, value, bold_value=False):
        p = left.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.tab_stops.add_tab_stop(Inches(2.3))
        r = p.add_run(label + "\t: ")
        set_run_font(r, size=12)
        r = p.add_run(value)
        set_run_font(r, size=12, bold=bold_value)
        return p

    left.paragraphs[0]._element.getparent().remove(left.paragraphs[0]._element)
    item("NIM", "L200240265")
    item("Nama", "Yonan Fadhilah M R")
    item("Nama Dosen Pengampu", "Geri Gebyar Giwangkoro")
    p = left.add_paragraph()
    p.paragraph_format.left_indent = Inches(2.3)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("S.kom., M.Kom.")
    set_run_font(r, size=12)
    item("Nama Asisten", "1. Suryani")
    p = left.add_paragraph()
    p.paragraph_format.left_indent = Inches(2.3)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Elmagfirah")
    set_run_font(r, size=12)
    item("Tanggal Praktikum", "18 Desember 2026")

    right.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    p = right.paragraphs[0]
    p.paragraph_format.space_after = Pt(28)
    r = p.add_run("Nilai Praktikum")
    set_run_font(r, size=12)
    p = right.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(": Tanda tangan :")
    set_run_font(r, size=12)

    for row in t.rows:
        row.cells[0].width = Inches(4.3)
        row.cells[1].width = Inches(1.7)
    t.columns[0].width = Inches(4.3)
    t.columns[1].width = Inches(1.7)


# ================================================================= COVER
for _ in range(2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)

lines = [
    ("LAPORAN PRAKTIKUM", 14),
    ("Data Warehouse dan Data Mining Kelas F", 12),
    ("MODUL 11", 13),
    ("Clustering: Algoritma K-Means", 12),
]
for text, size in lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(text)
    set_run_font(r, size=size, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
p.paragraph_format.space_after = Pt(0)
p.add_run().add_picture(os.path.join(BASE, "logo_ums_white.png"), width=Inches(4.2))

for text, size in [("Disusun oleh:", 12), ("Yonan Fadhilah Malik R", 12), ("L200240265", 12)]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    if text == "Disusun oleh:":
        p.paragraph_format.space_before = Pt(58)
    r = p.add_run(text)
    set_run_font(r, size=size, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(96)
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.0
r = p.add_run("TEKNIK INFORMATIKA")
set_run_font(r, bold=True)

for text in ["FAKULTAS KOMUNIKASI DAN INFORMATIKA",
             "UNIVERSITAS MUHAMMADIYAH SURAKARTA",
             "2025/2026"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(text)
    set_run_font(r, bold=True)

doc.add_page_break()

identity_table()

heading("MODUL 11", size=13, before=18, after=2)
heading("Clustering: Algoritma K-Means", size=12, before=0, after=8)

body("Modul 11 membahas clustering, yaitu teknik analisis dan eksplorasi data untuk "
     "mengidentifikasi subkelompok dalam data sehingga titik data dalam satu kelompok "
     "(cluster) saling mirip, sedangkan titik dari kelompok berbeda saling berbeda. "
     "Clustering termasuk unsupervised learning karena tidak memiliki ground truth atau "
     "label pembanding; pengelompokan dilakukan berdasarkan fitur atau karakteristik "
     "tiap titik data, misalnya kemiripan dengan Euclidean distance. Contoh penerapannya "
     "antara lain segmentasi pasar, segmentasi/kompresi citra, pengelompokan wilayah, "
     "dan pengelompokan dokumen berdasarkan topik.")
body("K-Means adalah metode clustering non-hierarki yang mempartisi data ke dalam satu "
     "atau lebih cluster. Algoritma diperkenalkan oleh J.B. MacQueen pada 1976. Langkah "
     "dasarnya adalah menentukan jumlah cluster, mengalokasikan data ke cluster, "
     "menghitung centroid (rata-rata) tiap cluster, mengalokasikan setiap data ke "
     "centroid terdekat, lalu mengulangi langkah centroid sampai tidak ada perpindahan "
     "data atau perubahan nilai melewati threshold. Jarak antara data dan centroid salah "
     "satunya dihitung dengan Euclidean distance.")
body("Bagian praktik (subbab 11.4, halaman 219-225) menggunakan Mall_Customers.csv yang "
     "berisi 200 pelanggan dan 5 kolom: CustomerID, Genre, Age, Annual Income (k$), "
     "dan Spending Score (1-100). Pengelompokan memakai dua fitur, yaitu Annual Income "
     "(k$) dan Spending Score (1-100), untuk menyegmentasi pelanggan. Sepuluh langkah "
     "praktikum mencakup impor library, membaca data, menampilkan lima data teratas, "
     "memfilter fitur, Elbow Method, scatterplot, melatih K-Means dengan lima cluster, "
     "melihat centroid, serta menginterpretasikan dan memvisualisasikan cluster. "
     "Kelompok pelanggan dengan pendapatan dan pengeluaran tinggi dapat menjadi target "
     "kampanye pemasaran.")
body("Tugas Praktikum 11.5 (halaman 225-226) meminta clustering lagu pada "
     "spotify_data.csv untuk mendapatkan playlist berdasarkan mood musik. Dataset "
     "berisi 17 kolom, tetapi fitur pengelompokan yang diminta adalah 14 kolom (rentang "
     "kolom 3-16 menurut modul). Karena fitur yang dipakai lebih dari dua, visualisasi "
     "hasil clustering dalam ruang 3D bersifat opsional untuk nilai maksimal. Laporan "
     "ini menjalankan langkah praktikum pada Mall_Customers.csv, lalu menerapkan "
     "langkah tersebut pada Spotify. Standardisasi, visualisasi 3D dengan PCA, dan "
     "pemeriksaan tambahan tanpa target ditandai sebagai tambahan dan dijelaskan "
     "alasannya.")

# ================================================================= PERCOBAAN 1
heading("Percobaan 1 — Memasukkan Library")
body("Percobaan pertama menyiapkan notebook. Berkas Tugas_11-L200240265.ipynb dibuat "
     "di folder Tugas_Modul_11 bersama Mall_Customers.csv, spotify_data.csv, dan "
     "logo_ums_white.png. Lingkungan yang dipakai adalah Python 3.14.6, pandas 3.0.3, "
     "NumPy 2.4.6, scikit-learn 1.9.0, matplotlib 3.11.0, dan seaborn 0.13.2.")
heading("Langkah 1 — Membuka Jupyter Notebook (halaman 219)", size=12, before=10, after=6)
numbered(1, "Jupyter Notebook dibuka dan notebook baru dibuat dengan nama "
            "Tugas_11-L200240265.ipynb di folder Tugas_Modul_11.")
heading("Langkah 2 — Memasukkan library (halaman 219)", size=12, before=10, after=6)
numbered(2, "Library yang diimpor adalah KMeans dari sklearn.cluster, numpy, pandas, "
            "seaborn, dan matplotlib.pyplot. Gaya grafik diatur dengan "
            "sns.set_style('darkgrid').")
code([
    "from sklearn.cluster import KMeans",
    "",
    "import numpy as np",
    "import pandas as pd",
    "",
    "import seaborn as sns",
    "import matplotlib.pyplot as plt",
    "sns.set_style(\"darkgrid\")",
])
body("Seluruh import berhasil dijalankan tanpa pesan kesalahan, sehingga kelima modul "
     "tersedia pada kernel.")

# ================================================================= PERCOBAAN 2
heading("Percobaan 2 — Membaca dan Memeriksa Dataset Mall_Customers")
body("Mall_Customers.csv berisi 200 baris dan 5 kolom. Kolom CustomerID bertipe int64, "
     "Genre bertipe teks, Age dan Annual Income (k$) bertipe int64, serta Spending "
     "Score (1-100) bertipe int64. Tidak ada nilai kosong dan tidak ada baris duplikat; "
     "Genre terdiri atas 112 Female dan 88 Male.")
heading("Langkah 3 — Membaca dataset (halaman 220)", size=12, before=10, after=6)
numbered(3, "Dataset dibaca dengan pd.read_csv('Mall_Customers.csv') dan disimpan "
            "pada variabel x.")
code(["x = pd.read_csv('Mall_Customers.csv')"])
heading("Langkah 4 — Menampilkan lima data teratas (halaman 220)", size=12, before=10, after=6)
numbered(4, "x.head() menampilkan lima pelanggan pertama. Baris pertama adalah "
            "pelanggan nomor 1, Male, usia 19 tahun, pendapatan 15 k$, dan Spending "
            "Score 39.")
code(["x.head()"])
caption("Tabel 1. Lima data teratas Mall_Customers.csv", before=8, after=4, keep=True)
rows1 = [[str(row["CustomerID"]), row["Genre"], str(row["Age"]),
          str(row["Annual Income (k$)"]), str(row["Spending Score (1-100)"])]
         for row in mall["head"]]
table(["CustomerID", "Genre", "Age", "Annual Income (k$)", "Spending Score (1-100)"],
      rows1, widths=[0.85, 0.75, 0.55, 1.35, 1.5])
caption("Tabel 2. Statistik deskriptif Mall_Customers.csv", before=8, after=4, keep=True)
rows2 = []
for col in ["CustomerID", "Age", "Annual Income (k$)", "Spending Score (1-100)"]:
    d = mall["describe"][col]
    rows2.append([col, idn(d["mean"], 4), idn(d["std"], 4), idn(d["min"], 2),
                  idn(d["50%"], 2), idn(d["max"], 2)])
table(["Atribut", "Mean", "Std", "Min", "Median", "Max"],
      rows2, widths=[1.55, 1.0, 1.0, 0.8, 0.8, 0.8])
body("Usia pelanggan berkisar 18-70 tahun dengan rata-rata 38,85 tahun. Pendapatan "
     "tahunan berkisar 15-137 k$ dengan rata-rata 60,56 k$ dan median 61,5 k$. "
     "Spending Score berkisar 1-99 dengan rata-rata 50,20 dan median 50.")
heading("Langkah 5 — Memfilter fitur (halaman 220-221)", size=12, before=10, after=6)
numbered(5, "Dua fitur yang dipakai sebagai dasar pengelompokan dipilih dengan "
            "filter(), yaitu Annual Income (k$) dan Spending Score (1-100). Hasilnya "
            "berupa matriks 200 x 2.")
code([
    "X = x.filter([\"Annual Income (k$)\", \"Spending Score (1-100)\"], axis = 1)",
    "X.head()",
])

# ================================================================= PERCOBAAN 3
heading("Percobaan 3 — Menentukan Jumlah Cluster dengan Elbow Method")
body("Elbow Method dijalankan untuk k = 1 sampai 14. Nilai WCSS (within cluster sum of "
     "squares) dicatat untuk setiap k, lalu digambarkan terhadap jumlah cluster. Titik "
     "siku kurva menunjukkan jumlah cluster yang optimal.")
heading("Langkah 6 — Menerapkan Elbow Method (halaman 221-222)", size=12, before=10, after=6)
numbered(6, "KMeans dijalankan untuk setiap k dengan init='k-means++', max_iter=300, "
            "n_init=10, dan random_state=0. Nilai inertia_ disimpan ke dalam list wcss "
            "dan diplot.")
code([
    "wcss = []",
    "",
    "for i in range(1, 15):",
    "    kmeans = KMeans(n_clusters = i, init = 'k-means++',",
    "                    max_iter = 300, n_init = 10, random_state = 0)",
    "    kmeans.fit(X)",
    "    wcss.append(kmeans.inertia_)",
    "",
    "plt.plot(range(1, 15), wcss)",
    "plt.title('The elbow method')",
    "plt.xlabel('Number of clusters')",
    "plt.ylabel('WCSS')",
    "plt.show()",
])
caption("Tabel 3. Nilai WCSS untuk k = 1 sampai 14 pada Mall_Customers.csv",
        before=8, after=4, keep=True)
ev = mall["elbow_values"]
rows3 = [[str(k), idn(ev[str(k)], 2), str(k + 7), idn(ev[str(k + 7)], 2)]
         for k in range(1, 8)]
table(["k", "WCSS", "k", "WCSS"], rows3, widths=[0.8, 1.65, 0.8, 1.65])
figure("fig_mall_elbow.png", 4.4,
       "Gambar 1. Kurva Elbow Method pada Mall_Customers.csv")
body("WCSS turun dari 269.981,28 pada k=1 menjadi 181.363,60 (k=2), 106.348,37 (k=3), "
     "73.679,79 (k=4), dan 44.448,46 (k=5), lalu 37.265,87 pada k=6. Penurunan dari "
     "k=4 ke k=5 masih 29.231,33, sedangkan dari k=5 ke k=6 tinggal 7.182,58 dan "
     "sesudahnya makin kecil sampai 13.000,93 pada k=14. Titik siku yang sesuai dengan "
     "modul adalah k=5, yaitu lima segmen pelanggan.")

# ================================================================= PERCOBAAN 4
heading("Percobaan 4 — Visualisasi Sebaran Data")
body("Visualisasi dua fitur memperlihatkan struktur data sebelum clustering. Pola titik "
     "memperkuat dugaan adanya lima kelompok: pendapatan rendah-pengeluaran rendah, "
     "pendapatan rendah-pengeluaran tinggi, kelompok tengah, pendapatan tinggi-"
     "pengeluaran rendah, dan pendapatan tinggi-pengeluaran tinggi.")
heading("Langkah 7 — Scatterplot fitur (halaman 222-223)", size=12, before=10, after=6)
numbered(7, "Scatterplot dibuat dengan sumbu x Annual Income (k$) dan sumbu y Spending "
            "Score (1-100). Semua titik diberi warna hijau dengan c=['green'].")
code([
    "sns.scatterplot(data = X, x=\"Annual Income (k$)\",",
    "                y=\"Spending Score (1-100)\", c = [\"green\"])",
    "plt.show()",
])
figure("fig_mall_scatter.png", 4.7,
       "Gambar 2. Sebaran Annual Income dan Spending Score")

# ================================================================= PERCOBAAN 5
heading("Percobaan 5 — Clustering K-Means dan Interpretasi")
body("Model K-Means dilatih dengan lima cluster sesuai hasil Elbow Method. Centroids "
     "dan label cluster kemudian dipakai untuk menafsirkan segmen pelanggan serta "
     "memvisualisasikan hasil clustering.")
heading("Langkah 8 — Melatih K-Means lima cluster (halaman 223)", size=12, before=10, after=6)
numbered(8, "Model KMeans diinisialisasi dengan n_clusters=5, init='k-means++', "
            "max_iter=300, n_init=10, dan random_state=0, lalu fit() dijalankan pada X. "
            "Modul menuliskan KMeans(n_clusters=5) tanpa parameter lain; pada "
            "scikit-learn 1.9, default n_init='auto' hanya satu inisialisasi dan di "
            "lingkungan ini berhenti pada local optimum dengan inersia 67.275,17. "
            "Penambahan n_init=10 membuat proses sesuai keluaran modul, sedangkan "
            "random_state=0 hanya menetapkan urutan label agar dapat direproduksi.")
code([
    "model = KMeans(n_clusters=5, n_init=10, random_state=0)",
    "model.fit(X)",
])
body("Model berhasil dilatih dengan inersia 44.448,4554, sama dengan nilai WCSS k=5 "
     "pada Tabel 3. Himpunan lima centroid yang terbentuk identik dengan keluaran modul.")
heading("Langkah 9 — Melihat centroid (halaman 223-224)", size=12, before=10, after=6)
numbered(9, "Centroid tiap cluster dicetak dengan print(model.cluster_centers_); "
            "jumlah anggota tiap cluster dihitung dari model.labels_.")
code([
    "print(model.cluster_centers_)",
    "print('Inertia:', round(model.inertia_, 4))",
    "print(pd.Series(model.labels_).value_counts().sort_index())",
])
caption("Tabel 4. Centroid dan segmen pelanggan Mall_Customers.csv",
        before=8, after=4, keep=True)
seg_map = {
    0: "Pendapatan menengah, pengeluaran menengah",
    1: "Pendapatan tinggi, pengeluaran tinggi",
    2: "Pendapatan tinggi, pengeluaran rendah",
    3: "Pendapatan rendah, pengeluaran rendah",
    4: "Pendapatan rendah, pengeluaran tinggi",
}
rows4 = []
for i, c in enumerate(mall["centers"]):
    rows4.append([str(i), idn(c[0], 2), idn(c[1], 2),
                  str(mall["cluster_sizes"][str(i)]), seg_map[i]])
table(["Cluster", "Annual Income (k$)", "Spending Score", "Jumlah", "Segmen"],
      rows4, widths=[0.65, 1.35, 1.25, 0.7, 2.35], size=8.5)
body("Centroid cluster 0 berada di tengah (55,30; 49,52) dengan 81 pelanggan. Cluster 1 "
     "berada di kuadran pendapatan tinggi dan pengeluaran tinggi (86,54; 82,13) dengan "
     "39 pelanggan. Cluster 2 memiliki pendapatan tinggi tetapi pengeluaran rendah "
     "(88,20; 17,11) sebanyak 35 pelanggan. Cluster 3 memiliki pendapatan dan "
     "pengeluaran rendah (26,30; 20,91) sebanyak 23 pelanggan, sedangkan cluster 4 "
     "berpendapatan rendah tetapi pengeluaran tinggi (25,73; 79,36) sebanyak 22 "
     "pelanggan. Totalnya 200 pelanggan.")
heading("Langkah 10 — Interpretasi dan visualisasi cluster (halaman 224-225)",
        size=12, before=10, after=6)
numbered(10, "Cluster divisualisasikan dengan warna berbeda menggunakan cmap='rainbow', "
             "lalu centroid digambar sebagai titik hitam. Segmen dengan pendapatan "
             "tahunan dan skor pengeluaran sama-sama tinggi adalah cluster dengan "
             "centroid (86,54; 82,13), yaitu 39 pelanggan; kelompok ini paling tepat "
             "menjadi target kampanye pemasaran.")
code([
    "sns.scatterplot(data = X, x=\"Annual Income (k$)\",",
    "                y=\"Spending Score (1-100)\", c = model.labels_,",
    "                cmap='rainbow')",
    "",
    "sns.scatterplot(x = model.cluster_centers_[:, 0],",
    "                y = model.cluster_centers_[:, 1], c = ['black'])",
    "plt.show()",
])
figure("fig_mall_clusters.png", 4.7,
       "Gambar 3. Hasil clustering pelanggan Mall_Customers.csv")
body("Modul menyebut cluster ke-4 (indeks 3) sebagai pemilik kedua koordinat tertinggi, "
     "padahal daftar centroid yang ditampilkan modul sendiri menempatkan (86,54; 82,13) "
     "pada baris ketiga (indeks 2). Karena nomor cluster bergantung pada inisialisasi, "
     "laporan ini menentukan segmen berdasarkan nilai centroid, bukan nomor label. "
     "Dengan demikian, lima segmen yang terbentuk sama dengan modul: pendapatan dan "
     "pengeluaran tinggi (39 pelanggan) adalah target utama, diikuti pendapatan tinggi-"
     "pengeluaran rendah, pendapatan rendah-pengeluaran tinggi, pendapatan rendah-"
     "pengeluaran rendah, serta kelompok menengah.")

# ================================================================= TUGAS
heading("Tugas Praktikum", before=16)
heading("Soal", before=8, after=4)
body("Spotify adalah layanan streaming musik, podcast, dan video digital yang memberi "
     "akses ke jutaan lagu dan konten lain dari artis di seluruh dunia. Fitur seperti "
     "Discover Weekly, Daily Mix, dan Spotify Wrapped memanfaatkan teknologi sistem "
     "rekomendasi. Pada tugas kali ini dilakukan eksperimen dengan Spotify dataset, "
     "yaitu file spotify_data.csv (tautan dataset pada bagian alat dan bahan modul). "
     "Setelah mengunduh dataset, lakukan pengelompokan data lagu Spotify untuk "
     "mendapatkan playlist berdasarkan mood dari musik dengan mengikuti langkah-langkah "
     "seperti pada sesi praktikum sebelumnya.")
body("Dataset terdiri atas 17 kolom, tetapi yang digunakan sebagai fitur dalam "
     "pengelompokan hanya 14 kolom dari kolom 3 sampai kolom 16. Beberapa hal yang "
     "perlu diperhatikan: (a) pada sesi praktikum sebagai dasar penentuan cluster hanya "
     "digunakan dua fitur, sedangkan pada tugas ini digunakan 14 fitur yang berbeda; "
     "(b) karena fitur yang digunakan lebih dari dua, untuk memvisualisasikan hasil "
     "pengelompokan perlu dilakukan plot dalam ruang 3 dimensi (opsional untuk nilai "
     "yang lebih maksimal).")
heading("Jawab:", before=8, after=4)

# ---- Tugas 1
heading("Tugas 1 — Membaca dan Memeriksa Dataset Spotify", size=12, before=8, after=4)
body("Dataset Spotify berisi 2.017 baris dan 17 kolom dengan 0 nilai kosong serta 0 baris "
     "duplikat penuh. Susunan kolomnya adalah satu kolom nomor baris (Unnamed: 0), tiga "
     "belas fitur audio (acousticness, danceability, duration_ms, energy, "
     "instrumentalness, key, liveness, loudness, mode, speechiness, tempo, "
     "time_signature, valence), satu kolom target biner, dan dua kolom teks (song_title "
     "dan artist). Kolom numerik berjumlah 14, yaitu tiga belas fitur audio ditambah "
     "target. Pada 14 kolom numerik terdapat 6 baris duplikat; baris tersebut dibiarkan "
     "karena modul tidak meminta penghapusan. Kolom target berisi 997 lagu bernilai 0 "
     "dan 1.020 lagu bernilai 1.")
code([
    "spotify = pd.read_csv('spotify_data.csv')",
    "print('Shape:', spotify.shape)",
    "spotify.head()",
    "spotify.info()",
    "print('Nilai kosong:', int(spotify.isnull().sum().sum()))",
    "print('Baris duplikat:', int(spotify.duplicated().sum()))",
    "print('Kolom:', list(spotify.columns))",
])
caption("Tabel 5. Statistik deskriptif 14 fitur numerik spotify_data.csv",
        before=8, after=4, keep=True)
rows5 = []
for col in spot["feature_cols"]:
    d = spot["describe"][col]
    rows5.append([col, statfmt(d["mean"]), statfmt(d["std"]), statfmt(d["min"]),
                  statfmt(d["50%"]), statfmt(d["max"])])
table(["Atribut", "Mean", "Std", "Min", "Median", "Max"],
      rows5, widths=[1.6, 1.0, 0.95, 0.95, 0.95, 1.0], size=8)
body("Satuan antarfitu sangat berbeda. duration_ms berkisar 16.042-1.004.627 ms dengan "
     "rata-rata 246.306,2 ms, sedangkan acousticness, danceability, energy, "
     "instrumentalness, liveness, speechiness, dan valence berada pada rentang 0-1. "
     "Tempo berkisar 47,86-219,33 BPM dengan rata-rata 121,60; loudness bernilai "
     "negatif -33,10 sampai -0,31; key berupa kode 0-11; mode dan target berupa 0/1; "
     "time_signature didominasi nilai 4; valence rata-rata 0,497. Karena perbedaan "
     "satuan itu, 14 fitur perlu distandardisasi sebelum dihitung jarak Euclidean.")
code([
    "feature_cols = [",
    "    'acousticness', 'danceability', 'duration_ms', 'energy',",
    "    'instrumentalness', 'key', 'liveness', 'loudness', 'mode',",
    "    'speechiness', 'tempo', 'time_signature', 'valence', 'target',",
    "]",
    "X_spotify = spotify[feature_cols]   # 2017 x 14",
    "X_spotify.describe().T.round(3)",
])

# ---- Tugas 2
heading("Tugas 2 — Clustering Lagu Spotify dan Playlist Mood", size=12, before=12, after=4)
body("StandardScaler dipakai agar setiap fitur memiliki rata-rata 0 dan simpangan baku "
     "1. Tanpa standardisasi, duration_ms (puluhan ribu sampai sejuta milidetik) "
     "mendominasi jarak Euclidean sehingga cluster hanya memisahkan lagu berdasarkan "
     "durasi, bukan mood. Standardisasi adalah tambahan yang diperlukan untuk clustering "
     "14 fitur bersatuan berbeda; langkah K-Means dan parameter lainnya tetap mengikuti "
     "modul.")
code([
    "from sklearn.preprocessing import StandardScaler",
    "",
    "scaler = StandardScaler()",
    "X_scaled = scaler.fit_transform(X_spotify)",
])
body("Elbow Method dijalankan untuk k = 1 sampai 14 pada data terstandardisasi dengan "
     "parameter yang sama seperti praktik: init='k-means++', max_iter=300, n_init=10, "
     "dan random_state=0.")
code([
    "wcss_s = []",
    "",
    "for i in range(1, 15):",
    "    kmeans = KMeans(n_clusters = i, init = 'k-means++',",
    "                    max_iter = 300, n_init = 10, random_state = 0)",
    "    kmeans.fit(X_scaled)",
    "    wcss_s.append(kmeans.inertia_)",
    "",
    "plt.figure(figsize=(7.6, 4.8))",
    "plt.plot(range(1, 15), wcss_s)",
    "plt.title('The elbow method')",
    "plt.xlabel('Number of clusters')",
    "plt.ylabel('WCSS')",
    "plt.show()",
])
caption("Tabel 6. Nilai WCSS untuk k = 1 sampai 14 pada spotify_data.csv (14 fitur)",
        before=8, after=4, keep=True)
evs = spot["elbow_values"]
rows6 = [[str(k), idn(evs[str(k)], 2), str(k + 7), idn(evs[str(k + 7)], 2)]
         for k in range(1, 8)]
table(["k", "WCSS", "k", "WCSS"], rows6, widths=[0.8, 1.65, 0.8, 1.65])
figure("fig_spotify_elbow.png", 4.7,
       "Gambar 4. Kurva Elbow Method pada spotify_data.csv (14 fitur terstandardisasi)")
body("WCSS menurun dari 28.238,00 pada k=1 menjadi 24.554,08 (k=2), 22.404,92 (k=3), "
     "21.064,99 (k=4), 19.873,65 (k=5), dan 18.877,98 (k=6), lalu 14.498,23 pada k=14. "
     "Penurunan terbesar terjadi pada k=1 ke k=2; sesudah k=4 penurunan makin landai "
     "(1.191,34 dari k=4 ke k=5 dan 995,67 dari k=5 ke k=6). Kurva tidak memiliki siku "
     "setajam Mall_Customers karena data 14 dimensi lebih tersebar. Dengan penurunan "
     "yang mulai landai di sekitar k=5 dan kebutuhan lima playlist mood yang dapat "
     "ditafsirkan, dipilih k=5.")
code([
    "model_spotify = KMeans(n_clusters=5, init='k-means++', max_iter=300,",
    "                       n_init=10, random_state=0)",
    "model_spotify.fit(X_scaled)",
    "print('Inertia:', round(model_spotify.inertia_, 4))",
])
body("Model terbentuk dengan inersia 19.873,6491 dan lima cluster berukuran 580, 222, "
     "391, 171, dan 653 lagu. Profil rata-rata setiap cluster dalam satuan asli "
     "ditunjukkan pada Tabel 7; durasi ditampilkan dalam detik agar mudah dibaca.")
caption("Tabel 7. Profil rata-rata 14 fitur untuk setiap cluster Spotify",
        before=8, after=4, keep=True)
prof = spot["profiles"]
rows7 = []
for col in spot["feature_cols"]:
    row = [col]
    for c in range(5):
        v = prof[str(c)][col]
        if col == "duration_ms":
            row.append(idn(v / 1000, 1))
        elif col in ("key", "loudness", "tempo", "time_signature"):
            row.append(idn(v, 2))
        else:
            row.append(idn(v, 3))
    rows7.append(row)
rows7.append(["Jumlah lagu"] + [str(prof[str(c)]["count"]) for c in range(5)])
table(["Atribut", "C0", "C1", "C2", "C3", "C4"], rows7,
      widths=[1.55, 0.95, 0.95, 0.95, 0.95, 0.95], size=7.5)
body("Cluster 3 (171 lagu) adalah kelompok akustik dan melankolis: acousticness 0,799 "
     "(jauh di atas rata-rata data 0,188), energy 0,229, loudness -14,83, valence 0,229, "
     "instrumentalness 0,364, dan durasi rata-rata 291,0 detik; contoh lagu terdekat "
     "centroid adalah Trust karya Roy Hargrove dan Blue Ballad karya Phil Woods. "
     "Cluster 2 (391 lagu) adalah kelompok energik, cepat, dan intens: energy 0,836, "
     "tempo 139,36 BPM, loudness -4,80, liveness 0,328, tetapi valence hanya 0,369 dan "
     "danceability 0,469; contohnya Dirty Waters karya Into Oblivion dan Heroes (we "
     "could be) karya Alesso.")
body("Cluster 1 (222 lagu) adalah kelompok hip-hop/rap dengan speechiness 0,300 (rata-"
     "rata data 0,093), danceability 0,693, valence 0,524, energy 0,665, dan proporsi "
     "target 0,811; contohnya Now You Do karya A-1 dan Dead Wrong karya Hanni El "
     "Khatib. Cluster 4 (653 lagu) dan cluster 0 (580 lagu) sama-sama pop/dance ceria: "
     "cluster 4 memiliki danceability 0,689, energy 0,699, valence 0,568, "
     "instrumentalness 0,218, durasi 274,8 detik, dan target 0,992; cluster 0 memiliki "
     "danceability 0,660, energy 0,698, valence 0,572, durasi 220,5 detik, dan target "
     "0,003. Keduanya berbeda tajam pada target karena target termasuk 14 kolom numerik "
     "yang diminta modul, bukan karena mood. Contoh lagu cluster 4 adalah Night And Day "
     "karya Hot Chip dan Vowels = space and time karya Grimes; contoh cluster 0 adalah "
     "The Best Crew karya Tep No dan No Vacancy karya OneRepublic.")
caption("Tabel 8. Ringkasan playlist mood hasil clustering 14 fitur", before=8, after=4,
        keep=True)
names = [
    ("Pop/dance ceria; target rendah", 0),
    ("Hip-hop/rap; speechiness tinggi", 1),
    ("Energik, cepat, intens", 2),
    ("Akustik, tenang, melankolis", 3),
    ("Pop/dance ceria; target tinggi", 4),
]
near = spot["nearest_songs"]
rows8 = []
for desc, c in names:
    songs = near[str(c)][:2]
    song_txt = "; ".join(f"{s['title']} — {s['artist']}" for s in songs)
    rows8.append([str(c), str(prof[str(c)]["count"]), desc, song_txt])
table(["Cluster", "Jumlah", "Profil playlist", "Contoh lagu terdekat centroid"],
      rows8, widths=[0.65, 0.65, 1.45, 3.75], size=8,
      aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER,
              WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])

heading("Visualisasi 3D Hasil Clustering", size=12, before=12, after=4)
body("Karena clustering memakai 14 fitur, hasilnya divisualisasikan dalam ruang 3D. "
     "PCA mereduksi 14 fitur terstandardisasi menjadi tiga komponen utama; ketiganya "
     "menjelaskan 20,35%, 11,17%, dan 10,49% varians (total 42,01%). Komponen PC1 "
     "bermuatan positif pada energy dan loudness serta negatif pada acousticness; PC2 "
     "bermuatan positif pada danceability dan valence; PC3 bermuatan positif pada "
     "duration_ms, instrumentalness, dan target. Karena hanya 42,01% varians yang "
     "ditampilkan, titik-titik antarklaster masih tampak tumpang tindih.")
code([
    "from sklearn.decomposition import PCA",
    "",
    "pca = PCA(n_components=3, random_state=0)",
    "pcs = pca.fit_transform(X_scaled)",
    "centers_pca = pca.transform(model_spotify.cluster_centers_)",
])
figure("fig_spotify_3d_pca.png", 4.8,
       "Gambar 5. Visualisasi 3D cluster Spotify dengan PCA tiga komponen")
body("Visualisasi kedua memakai tiga fitur mood langsung, yaitu danceability, energy, "
     "dan valence, dengan warna cluster hasil model 14 fitur. Kelompok akustik terlihat "
     "di daerah energy rendah, kelompok energik-intens berada di energy tinggi dengan "
     "valence rendah, sedangkan kelompok pop/dance berada di danceability dan valence "
     "tinggi. Kode warna diambil dari label cluster yang sama dengan Gambar 5.")
figure("fig_spotify_3d_mood.png", 4.8,
       "Gambar 6. Visualisasi 3D cluster Spotify pada ruang danceability-energy-valence")

heading("Pemeriksaan Tambahan — 13 Fitur Audio tanpa Target", size=12, before=12, after=4)
body("Karena target adalah label biner dan bukan atribut audio, dilakukan pemeriksaan "
     "tambahan dengan 13 fitur audio saja (tanpa target), tetap distandardisasi dan "
     "dengan K-Means lima cluster. Pemeriksaan ini tidak menggantikan hasil utama 14 "
     "fitur sesuai modul; tujuannya melihat apakah playlist mood menjadi lebih bersih.")
code([
    "audio_cols = [c for c in feature_cols if c != 'target']",
    "X_audio = StandardScaler().fit_transform(spotify[audio_cols])",
    "model_audio = KMeans(n_clusters=5, init='k-means++', max_iter=300,",
    "                     n_init=10, random_state=0)",
    "model_audio.fit(X_audio)",
])
caption("Tabel 9. Profil cluster Spotify tanpa target (13 fitur audio)",
        before=8, after=4, keep=True)
ap = spot["audio_only"]["profiles"]
asize = spot["audio_only"]["sizes"]
rows9 = []
for c in range(5):
    d = ap[str(c)]
    rows9.append([str(c), str(asize[str(c)]), idn(d["acousticness"], 3),
                  idn(d["energy"], 3), idn(d["valence"], 3),
                  idn(d["speechiness"], 3), idn(d["instrumentalness"], 3)])
table(["Cluster", "Jumlah", "acousticness", "energy", "valence", "speechiness",
       "instrumentalness"], rows9,
      widths=[0.65, 0.7, 0.95, 0.9, 0.9, 0.95, 1.05], size=8)
body("Tanpa target, cluster 0 (178 lagu) adalah akustik tenang/melankolis dengan "
     "acousticness 0,799, energy 0,238, valence 0,229, dan instrumentalness 0,344. "
     "Cluster 1 (233 lagu) adalah energik instrumental dengan instrumentalness 0,710, "
     "energy 0,754, danceability 0,637, dan valence 0,478; cluster 2 (592 lagu) adalah "
     "energik cepat/intens dengan energy 0,774, tempo 134,27 BPM, loudness -5,33, dan "
     "valence 0,365. Cluster 3 (219 lagu) adalah hip-hop/rap dengan speechiness 0,308, "
     "danceability 0,691, dan valence 0,536; cluster 4 (795 lagu) adalah ceria/dance-"
     "pop dengan danceability 0,706, valence 0,650, energy 0,695, dan tempo 112,75 BPM. "
     "Kelima kelompok ini lebih langsung menggambarkan mood: akustik/melankolis, "
     "instrumental energik, intens, rap, dan ceria.")

caption("Tabel 10. Ringkasan hasil Tugas Praktikum Modul 11", before=12, after=4,
        keep=True)
rows10 = [
    ["Mall_Customers.csv", "200 baris x 5 kolom; 0 kosong; 0 duplikat; fitur: Annual Income (k$) dan Spending Score (1-100)"],
    ["Elbow Mall_Customers", "k=1..14; WCSS 269.981,28 -> 13.000,93; elbow di k=5 (WCSS 44.448,46)"],
    ["Cluster Mall_Customers", "5 cluster; centroid sama dengan modul; ukuran 81, 39, 35, 23, 22; target promosi 39 pelanggan pada centroid (86,54; 82,13)"],
    ["spotify_data.csv", "2.017 baris x 17 kolom; 0 kosong; 0 duplikat penuh; 14 fitur numerik (2.017 x 14)"],
    ["Elbow Spotify", "k=1..14; WCSS 28.238,00 -> 14.498,23; dipilih k=5 (WCSS 19.873,65)"],
    ["Cluster Spotify 14 fitur", "5 cluster; ukuran 580, 222, 391, 171, 653; inersia 19.873,6491; PCA 3 komponen menjelaskan 42,01% varians"],
    ["Tambahan 13 fitur audio", "5 cluster; ukuran 178, 233, 592, 219, 795; profil mood lebih bersih tanpa target"],
]
table(["Bagian", "Hasil"], rows10, widths=[1.55, 4.95], size=8.5,
      aligns=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])

# ================================================================= KESIMPULAN
heading("Kesimpulan", before=16)
body("1. Praktikum Modul 11 pada Mall_Customers.csv menghasilkan lima segmen pelanggan "
     "dengan Elbow Method di k=5 (WCSS 44.448,46). Model K-Means dengan n_init=10 dan "
     "random_state=0 memberi himpunan centroid yang sama dengan modul; segmen dengan "
     "pendapatan tahunan dan skor pengeluaran tertinggi berpusat di (86,54; 82,13) dan "
     "berisi 39 pelanggan sehingga paling tepat menjadi target kampanye pemasaran. "
     "Dua tambahan parameter pada scikit-learn 1.9 diperlukan karena default n_init='auto' "
     "hanya satu inisialisasi dan dapat berhenti di local optimum.")
body("2. Pada spotify_data.csv (2.017 lagu, 17 kolom), 14 fitur numerik "
     "(tiga belas fitur audio dan target) distandardisasi lalu dikelompokkan menjadi "
     "lima cluster dengan k=5 (inersia 19.873,6491). Ukuran cluster 580, 222, 391, 171, "
     "dan 653 lagu. Profilnya adalah pop/dance ceria dengan target rendah (C0), "
     "hip-hop/rap dengan speechiness tinggi (C1), energik cepat/intens (C2), akustik "
     "tenang/melankolis (C3), dan pop/dance ceria dengan target tinggi (C4).")
body("3. Visualisasi 3D terpenuhi melalui PCA tiga komponen (42,01% varians) dan ruang "
     "mood danceability-energy-valence. Karena target adalah label biner, C0 dan C4 "
     "terbelah terutama oleh target, bukan mood. Pemeriksaan tambahan tanpa target "
     "menghasilkan lima kelompok mood yang lebih bersih: akustik melankolis, instrumental "
     "energik, intens, rap, dan ceria/dance-pop. Hasil clustering tetap eksploratif "
     "karena batas antarklaster saling tumpang tindih, sehingga nama playlist merupakan "
     "interpretasi, bukan label pasti.")
body("4. Algoritma K-Means mudah diterapkan dan centroidnya dapat ditafsirkan, tetapi "
     "hasilnya sensitif terhadap satuan fitur, jumlah cluster, dan inisialisasi. "
     "Standardisasi, pemilihan k melalui Elbow Method, dan pemeriksaan konsistensi "
     "profil perlu dilakukan sebelum hasil clustering dipakai untuk segmentasi pasar "
     "atau playlist.")

doc.core_properties.title = "F_L200240265Yonan Fadhilah Malik R_Modul11"
doc.core_properties.author = "Yonan Fadhilah Malik R"
doc.save(OUT)
print("saved:", OUT)
