
import streamlit as st

# Judul aplikasi
st.title("Profil Mahasiswa")
st.write("Silakan isi data diri Anda.")

# Input data mahasiswa
nama = st.text_input("Masukkan Nama")
nim = st.text_input("Masukkan NIM")

prodi = st.selectbox(
    "Pilih Program Studi",
    ["Sains Data", "Informatika", "Sistem Informasi", "Teknik Informatika"]
)

# Menampilkan hasil
st.subheader("Hasil Data Mahasiswa")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Nama", nama if nama else "-")

with col2:
    st.metric("NIM", nim if nim else "-")

with col3:
    st.metric("Program Studi", prodi)
