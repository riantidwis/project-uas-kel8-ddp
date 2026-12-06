import streamlit as st

st.set_page_config(page_title="Sistem Jadwal Ronda", layout="wide")

# Variabel untuk menyimpan data selama aplikasi berjalan
if "warga" not in st.session_state:
    st.session_state.warga = [
        {"nama": "Budi", "alamat": "RT 01"},
        {"nama": "Andi", "alamat": "RT 01"},
        {"nama": "Rudi", "alamat": "RT 02"}
    ]
if "jadwal" not in st.session_state:
    st.session_state.jadwal = []
if "laporan" not in st.session_state:
    st.session_state.laporan = []

st.title("Jadwal & Piket Ronda")
st.subheader("Sistem Informasi Keamanan Lingkungan")
st.write("Aplikasi untuk mengelola data warga, jadwal ronda, dan laporan keamanan.")

st.info("Pilih salah satu dari 4 halaman melalui menu navigasi di sebelah kiri.")
c1, c2, c3 = st.columns(3)
c1.metric("Jumlah Warga", len(st.session_state.warga))
c2.metric("Jumlah Jadwal", len(st.session_state.jadwal))
c3.metric("Jumlah Laporan", len(st.session_state.laporan))

st.subheader("Tujuan Aplikasi")
st.write("Membantu warga membagi jadwal piket, mendata petugas, dan mencatat kondisi keamanan lingkungan.")

st.subheader("Petunjuk Penggunaan")
petunjuk = [
    "Masukkan nama warga melalui halaman Data Warga.",
    "Buat jadwal petugas melalui halaman Jadwal Ronda.",
    "Catat kejadian melalui halaman Laporan Keamanan.",
    "Periksa data pada setiap halaman."
]
for nomor, langkah in enumerate(petunjuk, start=1):
    st.write(f"{nomor}. {langkah}")
st.success("Mari bersama menjaga keamanan lingkungan!")
