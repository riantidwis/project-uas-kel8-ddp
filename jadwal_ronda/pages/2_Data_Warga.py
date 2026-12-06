import streamlit as st
from modules import tambah_warga

st.set_page_config(page_title="Data Warga", layout="wide")
st.title("Data Warga")
st.write("Tambahkan dan lihat warga yang dapat mengikuti kegiatan ronda.")

with st.form("form_warga"):
    nama = st.text_input("Nama warga", placeholder="Contoh: Pak Joko")
    alamat = st.text_input("Alamat / RT", placeholder="Contoh: RT 01")
    tambah = st.form_submit_button("Tambah Warga")

if tambah:
    if nama.strip() == "" or alamat.strip() == "":
        st.error("Nama dan alamat wajib diisi.")
    else:
        sudah_ada = False
        for warga in st.session_state.warga:
            if warga["nama"].lower() == nama.strip().lower():
                sudah_ada = True
                break
        if sudah_ada:
            st.warning("Nama warga sudah terdaftar.")
        else:
            tambah_warga(st.session_state.warga, nama, alamat)
            st.success(f"Data {nama} berhasil ditambahkan.")

st.subheader(f"Daftar Warga ({len(st.session_state.warga)} orang)")
for nomor, warga in enumerate(st.session_state.warga, start=1):
    st.write(f"{nomor}. **{warga['nama']}** — {warga['alamat']}")