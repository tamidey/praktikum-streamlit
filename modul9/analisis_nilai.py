import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Analisis Nilai Mahasiswa",
    layout="wide"
)

# Judul aplikasi
st.title("Analisis Nilai Mahasiswa")
st.write("Aplikasi untuk menganalisis nilai mahasiswa berdasarkan UTS dan UAS.")

# Membaca data
df = pd.read_csv("nilai.csv")

# Menghitung nilai akhir
df["nilai_akhir"] = (0.4 * df["nilai_uts"]) + (0.6 * df["nilai_uas"])

# Sidebar filter program studi
st.sidebar.header("Filter Data")

pilihan_prodi = st.sidebar.multiselect(
    "Pilih Program Studi",
    options=df["prodi"].unique(),
    default=df["prodi"].unique()
)

# Filter data
df_filter = df[df["prodi"].isin(pilihan_prodi)]

# Menampilkan tabel data
st.subheader("Data Nilai Mahasiswa")
st.dataframe(df_filter, use_container_width=True)

# Menghitung KPI
if not df_filter.empty:

    rata_rata = df_filter["nilai_akhir"].mean()
    nilai_tertinggi = df_filter["nilai_akhir"].max()
    persentase_lulus = (
        (df_filter["nilai_akhir"] >= 60).sum()
        / len(df_filter)
    ) * 100

    # Menampilkan KPI
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rata-rata Nilai Akhir",
        f"{rata_rata:.2f}"
    )

    col2.metric(
        "Nilai Tertinggi",
        f"{nilai_tertinggi:.2f}"
    )

    col3.metric(
        "Persentase Nilai ≥ 60",
        f"{persentase_lulus:.2f}%"
    )

    # Grafik rata-rata nilai per prodi
    st.subheader("Rata-rata Nilai Akhir per Program Studi")

    rata_prodi = (
        df_filter.groupby("prodi")["nilai_akhir"]
        .mean()
    )

    st.bar_chart(rata_prodi)

   # Histogram nilai akhir
    st.subheader("Histogram Nilai Akhir Mahasiswa")

    hist_data = (
        df_filter["nilai_akhir"]
        .value_counts(bins=10)
        .sort_index()
    )
    hist_data.index = [
        f"{interval.left:.1f}–{interval.right:.1f}"
        for interval in hist_data.index
    ]

    st.bar_chart(hist_data)

else:
    st.warning("Silakan pilih minimal satu program studi.")
