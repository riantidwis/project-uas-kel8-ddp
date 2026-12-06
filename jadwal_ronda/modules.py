# Modul berisi function yang digunakan oleh halaman aplikasi.

from datetime import date

def tambah_warga(data_warga, nama, alamat):
    data_warga.append({"nama": nama.strip(), "alamat": alamat.strip()})

def tambah_jadwal(data_jadwal, tanggal, waktu, petugas, catatan):
    data_jadwal.append({
        "tanggal": str(tanggal), "waktu": waktu,
        "petugas": petugas, "catatan": catatan.strip()
    })

def tambah_laporan(data_laporan, tanggal, kategori, lokasi, keterangan):
    data_laporan.append({
        "tanggal": str(tanggal), "kategori": kategori,
        "lokasi": lokasi.strip(), "keterangan": keterangan.strip()
    })

def ambil_nama_warga(data_warga):
    daftar_nama = []
    for warga in data_warga:  # perulangan
        daftar_nama.append(warga["nama"])
    return daftar_nama

def cek_status_jadwal(tanggal):
    tanggal_hari_ini = date.today().isoformat()
    tanggal = str(tanggal)
    if tanggal < tanggal_hari_ini:
        return "Selesai"
    elif tanggal == tanggal_hari_ini:
        return "Hari ini"
    else:
        return "Akan datang"
