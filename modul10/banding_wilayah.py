import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Perbandingan Wilayah",
    layout="wide"
)

st.title("Perbandingan Omzet Penjualan Antarwilayah")

# Membaca data penjualan
BERKAS_DATA = Path(__file__).resolve().parent.parent / "data" / "penjualan.csv"
df = pd.read_csv(BERKAS_DATA)

# Menghitung omzet setiap transaksi
df["omzet"] = df["jumlah"] * df["harga_satuan"]

# Mengubah kolom tanggal menjadi format tanggal
df["tanggal"] = pd.to_datetime(df["tanggal"])

# Mengambil daftar wilayah
daftar_wilayah = sorted(df["wilayah"].unique())

# Memilih dua wilayah
st.subheader("Pilih Wilayah")

col1, col2 = st.columns(2)

with col1:
    wilayah1 = st.selectbox(
        "Pilih Wilayah Pertama",
        daftar_wilayah
    )

wilayah_kedua = [
    w for w in daftar_wilayah if w != wilayah1
]

with col2:
    wilayah2 = st.selectbox(
        "Pilih Wilayah Kedua",
        wilayah_kedua
    )

# Menghitung omzet masing-masing wilayah
omzet1 = df[df["wilayah"] == wilayah1]["omzet"].sum()
omzet2 = df[df["wilayah"] == wilayah2]["omzet"].sum()

# Menghitung selisih omzet
selisih = abs(omzet1 - omzet2)

# Menampilkan KPI
st.subheader("KPI Perbandingan Omzet")

k1, k2, k3 = st.columns(3)

k1.metric(
    f"Omzet {wilayah1}",
    f"Rp {omzet1:,.0f}".replace(",", ".")
)

k2.metric(
    f"Omzet {wilayah2}",
    f"Rp {omzet2:,.0f}".replace(",", ".")
)

k3.metric(
    "Selisih Omzet",
    f"Rp {selisih:,.0f}".replace(",", ".")
)

# Menentukan wilayah dengan omzet tertinggi
if omzet1 > omzet2:
    st.info(f"Omzet tertinggi diperoleh wilayah {wilayah1}.")
elif omzet2 > omzet1:
    st.info(f"Omzet tertinggi diperoleh wilayah {wilayah2}.")
else:
    st.info("Kedua wilayah memiliki omzet yang sama.")

# Menghitung omzet bulanan
st.subheader("Grafik Garis Omzet Bulanan")

df["bulan"] = df["tanggal"].dt.to_period("M").astype(str)

data_bulanan = (
    df[df["wilayah"].isin([wilayah1, wilayah2])]
    .groupby(["bulan", "wilayah"])["omzet"]
    .sum()
    .unstack(fill_value=0)
)

# Memastikan kedua wilayah ditampilkan
data_bulanan = data_bulanan.reindex(
    columns=[wilayah1, wilayah2],
    fill_value=0
)

# Menampilkan grafik garis
st.line_chart(data_bulanan)

# Menampilkan data penjualan
st.subheader("Data Penjualan")

data_pilihan = df[
    df["wilayah"].isin([wilayah1, wilayah2])
]

st.dataframe(data_pilihan, hide_index=True)
