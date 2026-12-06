import streamlit as st
from datetime import date
from modules import tambah_jadwal, ambil_nama_warga, cek_status_jadwal

st.set_page_config(page_title="Jadwal Ronda", layout="wide")
st.title("Jadwal Piket Ronda")
st.write("Tentukan tanggal, waktu, dan petugas ronda.")

nama_warga = ambil_nama_warga(st.session_state.warga)
with st.form("form_jadwal"):
    tanggal = st.date_input("Tanggal ronda", value=date.today())
    waktu = st.selectbox("Waktu ronda", [
        "20.00 - 22.00", "22.00 - 00.00",
        "00.00 - 02.00", "02.00 - 04.00"
    ])
    petugas = st.multiselect("Pilih petugas", nama_warga, accept_new_options=True)
    catatan = st.text_input("Catatan (opsional)")
    simpan = st.form_submit_button("Simpan Jadwal")

if simpan:
    if len(petugas) == 0:
        st.error("Pilih minimal satu petugas.")
    else:
        tambah_jadwal(st.session_state.jadwal, tanggal, waktu, petugas, catatan)
        st.success("Jadwal berhasil disimpan!")

st.subheader("Daftar Jadwal")
if len(st.session_state.jadwal) == 0:
    st.info("Belum ada jadwal ronda.")
else:
    for nomor, item in enumerate(st.session_state.jadwal, start=1):
        st.write(f"**{nomor}. {item['tanggal']} | {item['waktu']}**")
        st.write("Petugas: " + ", ".join(item["petugas"]))
        st.write("Status: " + cek_status_jadwal(item["tanggal"]))
        if item["catatan"]:
            st.caption("Catatan: " + item["catatan"])
        st.divider()