
import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
angka1 = st.number_input("Masukkan Angka Pertama", value=0)
angka2 = st.number_input("Masukkan Angka Kedua", value=0)

# Pilihan operasi
operasi = st.selectbox(
    "Pilih Operasi",
    ["+", "-", "x", ":", "pangkat"]
)

# Tombol hitung
if st.button("Hitung"):
    if operasi == "+":
        hasil = angka1 + angka2
    elif operasi == "-":
        hasil = angka1 - angka2
    elif operasi == "x":
        hasil = angka1 * angka2
    elif operasi == ":":
        if angka2 == 0:
            st.error("Tidak bisa membagi dengan nol!")
            hasil = None
        else:
            hasil = angka1 / angka2
    elif operasi == "pangkat":
        hasil = angka1 ** angka2

    if hasil is not None:
        st.success(f"Hasil perhitungan: {hasil}")
