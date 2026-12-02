
# cari_lanjut.py - Tugas Pengembangan Mandiri: Pencarian Lanjutan
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Praktikum 9 - Pencarian Lanjutan",
    layout="wide"
)

@st.cache_data
def muat_data():
    df = pd.read_csv("penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data()

st.title("Pencarian Data Penjualan")
st.write("Cari data menggunakan beberapa kata kunci dan rentang harga.")

# Input kata kunci
kata = st.text_input(
    "Kata kunci",
    placeholder="mis. buku, jakarta, mouse"
)

# Pilihan kolom pencarian
pilihan = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom = st.selectbox("Cari pada kolom", pilihan)

# Checkbox pencarian persis
persis = st.checkbox(
    "Cocok persis (huruf besar/kecil tidak dibedakan)"
)

# Filter rentang harga
st.subheader("Filter Rentang Harga")

harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())

rentang = st.slider(
    "Pilih rentang harga",
    min_value=harga_min,
    max_value=harga_max,
    value=(harga_min, harga_max),
    step=1000
)

kolom_teks = ["produk", "kategori", "wilayah"]

# Memulai pencarian
if kata:
    daftar_kata = [
        k.strip().lower()
        for k in kata.split(",")
        if k.strip()
    ]

    daftar = kolom_teks if kolom == "Semua kolom teks" else [kolom]

    # Mencocokkan beberapa kata kunci
    cocok = pd.Series(False, index=df.index)

    for kunci in daftar_kata:
        if persis:
            kondisi = df[daftar].apply(
                lambda s: s.str.lower() == kunci
            )
        else:
            kondisi = df[daftar].apply(
                lambda s: s.str.contains(
                    kunci,
                    case=False,
                    na=False,
                    regex=False
                )
            )

        cocok = cocok | kondisi.any(axis=1)

    hasil = df[cocok]

    # Menerapkan filter rentang harga
    hasil = hasil[
        (hasil["harga_satuan"] >= rentang[0]) &
        (hasil["harga_satuan"] <= rentang[1])
    ]

    # Menampilkan jumlah hasil pencarian
    st.write(
        f"Ditemukan **{len(hasil)}** baris "
        f"untuk kata kunci \"{kata}\"."
    )

    if hasil.empty:
        st.warning("Tidak ada data yang cocok. Coba kata kunci lain.")

    else:
        # Menghitung total omzet
        omzet = "Rp " + f"{hasil['total'].sum():,.0f}".replace(",", ".")
        st.metric("Total omzet hasil pencarian", omzet)

        # Menampilkan hasil
        st.dataframe(hasil, hide_index=True)

    # Tombol unduh CSV
    csv = hasil.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Unduh Hasil Pencarian (CSV)",
        data=csv,
        file_name="hasil_pencarian.csv",
        mime="text/csv"
    )

else:
    st.info("Ketik kata kunci untuk mulai mencari.")
