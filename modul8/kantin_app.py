

import streamlit as st
import pandas as pd

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Kasir Kantin Kampus",
    layout="wide"
)

# ==========================================
# 2. INISIALISASI SESSION STATE
# ==========================================

if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

# ==========================================
# 3. DATA MENU DAN HARGA
# ==========================================

menu_kantin = {
    "Nasi Goreng": 15000,
    "Mie Goreng": 12000,
    "Ayam Geprek": 18000,
    "Nasi Ayam": 17000,
    "Bakso": 13000,
    "Es Teh": 5000,
    "Es Jeruk": 7000
}

harga_tambahan = 2000

# Fungsi untuk menampilkan harga menu
def format_menu(menu):
    return f"{menu} - Rp{menu_kantin[menu]:,}".replace(",", ".")

# ==========================================
# 4. JUDUL DAN TEKS APLIKASI
# ==========================================

st.title("Aplikasi Kasir Kantin Kampus")

st.caption(
    "Aplikasi sederhana untuk pemesanan makanan dan minuman."
)

st.subheader("Sistem Pemesanan dan Rekap Pendapatan")

st.success("Aplikasi kasir siap digunakan!")

# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("Pengaturan Kasir")

    nama_kasir = st.text_input(
        "Nama Kasir",
        placeholder="Masukkan nama kasir"
    )

    shift = st.selectbox(
        "Pilih Shift Kerja",
        ["Pagi", "Siang"]
    )

    if st.button("Reset Seluruh Transaksi"):
        st.session_state.pesanan = []
        st.rerun()

# ==========================================
# 6. FORMULIR PEMESANAN
# ==========================================

st.subheader("Formulir Pemesanan")

with st.form("form_pemesanan", clear_on_submit=True):

    nama_pemesan = st.text_input(
        "Nama Pemesan",
        placeholder="Masukkan nama pemesan"
    )

    # Menu pertama
    st.write("**Menu Pertama**")

    menu_1 = st.selectbox(
        "Pilih Menu Pertama",
        list(menu_kantin.keys()),
        format_func=format_menu
    )

    jumlah_1 = st.number_input(
        "Jumlah Porsi Menu Pertama",
        min_value=1,
        step=1,
        value=1
    )

    # Menu kedua
    st.write("**Menu Kedua (Opsional)**")

    pilihan_menu_kedua = [
        "Tidak ada"
    ] + [
        menu for menu in menu_kantin.keys()
        if menu != menu_1
    ]

    menu_2 = st.selectbox(
        "Pilih Menu Kedua",
        pilihan_menu_kedua,
        format_func=lambda menu: (
            "Tidak ada" if menu == "Tidak ada"
            else format_menu(menu)
        )
    )

    jumlah_2 = st.number_input(
        "Jumlah Porsi Menu Kedua",
        min_value=1,
        step=1,
        value=1
    )

    # Checkbox tambahan
    tambahan = st.checkbox(
        "Tambahan Bumbu / Take-away (+Rp2.000)"
    )

    tombol_pesan = st.form_submit_button(
        "Tambah Pesanan"
    )

# ==========================================
# 7. VALIDASI DAN PERHITUNGAN
# ==========================================

if tombol_pesan:

    if not nama_pemesan.strip():

        st.error(
            "Nama pemesan tidak boleh kosong!"
        )

    else:

        # Menghitung harga menu pertama
        total = menu_kantin[menu_1] * jumlah_1

        daftar_menu = [
            f"{menu_1} ({jumlah_1} porsi)"
        ]

        # Menghitung harga menu kedua
        if menu_2 != "Tidak ada":

            total += menu_kantin[menu_2] * jumlah_2

            daftar_menu.append(
                f"{menu_2} ({jumlah_2} porsi)"
            )

        # Menambahkan biaya tambahan
        if tambahan:
            total += harga_tambahan

        # Menyimpan transaksi
        transaksi = {
            "Nama Pemesan": nama_pemesan.strip(),
            "Nama Kasir": nama_kasir,
            "Shift": shift,
            "Menu": ", ".join(daftar_menu),
            "Tambahan": "Ya" if tambahan else "Tidak",
            "Total Harga": total
        }

        st.session_state.pesanan.append(transaksi)

        st.success(
            f"Pesanan {nama_pemesan.strip()} berhasil ditambahkan!"
        )

# ==========================================
# 8. REKAP PESANAN DAN PENDAPATAN
# ==========================================

st.divider()

st.subheader(
    f"Rekap Pesanan Shift {shift}"
)

# Mengambil data berdasarkan shift
pesanan_shift = [
    data for data in st.session_state.pesanan
    if data["Shift"] == shift
]

if pesanan_shift:

    # Mengubah data menjadi DataFrame
    df_pesanan = pd.DataFrame(pesanan_shift)

    st.dataframe(
        df_pesanan,
        use_container_width=True,
        hide_index=True
    )

    # Menghitung total pendapatan
    total_pendapatan = df_pesanan["Total Harga"].sum()

    st.subheader("Total Pendapatan Kantin")

    st.metric(
        label=f"Pendapatan Shift {shift}",
        value=f"Rp{total_pendapatan:,.0f}".replace(",", ".")
    )

else:

    st.warning(
        f"Belum ada pesanan pada shift {shift}."
    )

# ==========================================
# 9. INFORMASI JUMLAH TRANSAKSI
# ==========================================

st.divider()

st.caption(
    f"Jumlah transaksi pada shift {shift}: "
    f"{len(pesanan_shift)} pesanan."
)
