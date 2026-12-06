JUDUL: JADWAL & PIKET RONDA / KEAMANAN LINGKUNGAN

STRUKTUR:
app.py
modules.py
pages/1_Beranda.py
pages/2_Jadwal_Ronda.py
pages/3_Data_Warga.py
pages/4_Laporan_Keamanan.py
requirements.txt

CARA MENJALANKAN:
1. Install Python.
2. Ekstrak file ZIP.
3. Buka CMD/Terminal di folder proyek.
4. Jalankan: pip install -r requirements.txt
5. Jalankan: streamlit run app.py

MATERI PYTHON:
- Variabel: nama, alamat, tanggal, waktu, kategori, lokasi, keterangan.
- Input: st.text_input, st.date_input, st.selectbox, st.multiselect, st.text_area.
- Perulangan: for dan enumerate.
- Percabangan: if, elif, else.
- Function: tambah_warga(), tambah_jadwal(), tambah_laporan(),
  ambil_nama_warga(), cek_status_jadwal().
- Modul: function dipisahkan di modules.py lalu diimpor ke halaman.

CATATAN:
Data disimpan sementara dengan st.session_state selama sesi aplikasi aktif.
Data belum tersimpan permanen ke database.
