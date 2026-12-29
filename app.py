# app.py
# Halaman utama AdsorpLab. File ini hanya mengatur TAMPILAN.
# Semua rumus dan validasi ada di perhitungan.py, riwayat di riwayat.py.

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from perhitungan import hitung_efisiensi, hitung_qe
from perhitungan import validasi_efisiensi, validasi_qe, validasi_tabel
from perhitungan import cari_indeks_terbaik
from riwayat import simpan_riwayat, baca_riwayat
from tentang import tampilkan_tentang

# ---------------------------------------------------------------
# Fungsi bantu kecil
# ---------------------------------------------------------------

def buat_detail_dasar(konsentrasi_awal, konsentrasi_akhir):
    return "C0=" + str(konsentrasi_awal) + ", Ce=" + str(konsentrasi_akhir)

def buat_detail_lengkap(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram):
    detail_dasar = buat_detail_dasar(konsentrasi_awal, konsentrasi_akhir)
    return detail_dasar + ", V=" + str(volume_liter) + ", m=" + str(massa_gram)

# ---------------------------------------------------------------
# Halaman 0: Beranda (Sambutan Awal)
# ---------------------------------------------------------------

def halaman_beranda():
    st.subheader("Selamat Datang di AdsorpLab 🧪")
    st.write("Aplikasi kalkulator dan analisis data proses adsorpsi berbasis web.")
    st.divider()
    st.write("**Daftar Menu yang Tersedia (pilih di panel kiri):**")
    st.markdown("""
    * **Kalkulator Efisiensi:** Menghitung persentase penyisihan adsorbat (`%Efisiensi`).
    * **Kalkulator Qe:** Menghitung kapasitas adsorpsi pada kesetimbangan (`mg/g`).
    * **Perbandingan Adsorben:** Membandingkan performa beberapa adsorben sekaligus lengkap dengan grafik.
    * **Riwayat:** Melihat dan mengunduh catatan hasil perhitungan sebelumnya dalam format CSV.
    * **Tentang:** Informasi pembuat aplikasi, mata kuliah, dan tautan aplikasi.
    """)
    st.info("👈 Silakan pilih salah satu menu di panel sebelah kiri untuk mulai menggunakan aplikasi.")

# ---------------------------------------------------------------
# Halaman 1: Kalkulator Efisiensi
# ---------------------------------------------------------------

def proses_efisiensi(konsentrasi_awal, konsentrasi_akhir):
    pesan_error = validasi_efisiensi(konsentrasi_awal, konsentrasi_akhir)
    if pesan_error != "":
        st.error(pesan_error)
    else:
        efisiensi = round(hitung_efisiensi(konsentrasi_awal, konsentrasi_akhir), 2)
        st.write("Efisiensi adsorpsi:", efisiensi, "%")
        detail = buat_detail_dasar(konsentrasi_awal, konsentrasi_akhir)
        simpan_riwayat([["Efisiensi", detail, efisiensi, "-"]])
        st.success("Hasil dihitung dan disimpan ke Riwayat.")

def halaman_efisiensi():
    st.header("Kalkulator Efisiensi Adsorpsi")
    st.write("Rumus: %Efisiensi = (C0 - Ce) / C0 x 100")
    konsentrasi_awal = st.number_input("Konsentrasi awal C0 (mg/L)", value=100.0)
    konsentrasi_akhir = st.number_input("Konsentrasi akhir Ce (mg/L)", value=20.0)
    if st.button("Hitung efisiensi"):
        proses_efisiensi(konsentrasi_awal, konsentrasi_akhir)

# ---------------------------------------------------------------
# Halaman 2: Kalkulator Kapasitas Adsorpsi (Qe)
# ---------------------------------------------------------------

def proses_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram):
    pesan_error = validasi_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram)
    if pesan_error != "":
        st.error(pesan_error)
    else:
        qe = round(hitung_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram), 2)
        st.write("Kapasitas adsorpsi (Qe):", qe, "mg/g")
        detail = buat_detail_lengkap(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram)
        simpan_riwayat([["Qe", detail, "-", qe]])
        st.success("Hasil dihitung dan disimpan ke Riwayat.")

def halaman_qe():
    st.header("Kalkulator Kapasitas Adsorpsi (Qe)")
    st.write("Rumus: Qe = (C0 - Ce) x V / m")
    konsentrasi_awal = st.number_input("Konsentrasi awal C0 (mg/L)", value=100.0)
    konsentrasi_akhir = st.number_input("Konsentrasi akhir Ce (mg/L)", value=20.0)
    volume_liter = st.number_input("Volume larutan V (L)", value=0.05)
    massa_gram = st.number_input("Massa adsorben m (gram)", value=0.1)
    if st.button("Hitung Qe"):
        proses_qe(konsentrasi_awal, konsentrasi_akhir, volume_liter, massa_gram)

# ---------------------------------------------------------------
# Halaman 3: Perbandingan Adsorben
# ---------------------------------------------------------------

def hitung_semua_adsorben(daftar_c0, daftar_ce, daftar_volume, daftar_massa):
    daftar_efisiensi = []
    daftar_qe = []
    for i in range(len(daftar_c0)):
        efisiensi = hitung_efisiensi(daftar_c0[i], daftar_ce[i])
        qe = hitung_qe(daftar_c0[i], daftar_ce[i], daftar_volume[i], daftar_massa[i])
        daftar_efisiensi.append(round(efisiensi, 2))
        daftar_qe.append(round(qe, 2))
    return daftar_efisiensi, daftar_qe

def gambar_grafik_batang(daftar_nama, daftar_nilai, judul, label_sumbu_y):
    gambar = plt.figure()
    plt.bar(daftar_nama, daftar_nilai)
    plt.title(judul)
    plt.ylabel(label_sumbu_y)
    st.pyplot(gambar)
    plt.close(gambar)

def tampilkan_tabel_hasil(daftar_nama, daftar_efisiensi, daftar_qe):
    baris_hasil = []
    for i in range(len(daftar_nama)):
        baris_hasil.append([daftar_nama[i], daftar_efisiensi[i], daftar_qe[i]])
    tabel_hasil = pd.DataFrame(baris_hasil, columns=["Adsorben", "Efisiensi (%)", "Qe (mg/g)"])
    st.dataframe(tabel_hasil)

def tampilkan_kesimpulan(daftar_nama, daftar_efisiensi, daftar_qe):
    indeks_efisiensi = cari_indeks_terbaik(daftar_efisiensi)
    indeks_qe = cari_indeks_terbaik(daftar_qe)
    if indeks_efisiensi == indeks_qe:
        st.write("Kesimpulan: adsorben terbaik adalah", daftar_nama[indeks_efisiensi])
        st.write("(efisiensi dan Qe tertinggi)")
    else:
        st.write("Efisiensi tertinggi:", daftar_nama[indeks_efisiensi])
        st.write("Qe tertinggi:", daftar_nama[indeks_qe])

def simpan_riwayat_perbandingan(daftar_nama, c0, ce, volume, massa, daftar_efisiensi, daftar_qe):
    daftar_baris = []
    for i in range(len(daftar_nama)):
        detail = daftar_nama[i] + " | " + buat_detail_lengkap(c0[i], ce[i], volume[i], massa[i])
        daftar_baris.append(["Perbandingan", detail, daftar_efisiensi[i], daftar_qe[i]])
    simpan_riwayat(daftar_baris)

def proses_perbandingan(tabel_isian):
    tabel_isian = tabel_isian.dropna()
    daftar_nama = tabel_isian["Adsorben"].tolist()
    c0 = tabel_isian["C0 (mg/L)"].tolist()
    ce = tabel_isian["Ce (mg/L)"].tolist()
    volume = tabel_isian["V (L)"].tolist()
    massa = tabel_isian["m (g)"].tolist()
    pesan_error = validasi_tabel(daftar_nama, c0, ce, volume, massa)
    if pesan_error != "":
        st.error(pesan_error)
    else:
        tampilkan_hasil_perbandingan(daftar_nama, c0, ce, volume, massa)

def tampilkan_hasil_perbandingan(daftar_nama, c0, ce, volume, massa):
    daftar_efisiensi, daftar_qe = hitung_semua_adsorben(c0, ce, volume, massa)
    tampilkan_tabel_hasil(daftar_nama, daftar_efisiensi, daftar_qe)
    gambar_grafik_batang(daftar_nama, daftar_efisiensi, "Perbandingan Efisiensi", "Efisiensi (%)")
    gambar_grafik_batang(daftar_nama, daftar_qe, "Perbandingan Qe", "Qe (mg/g)")
    tampilkan_kesimpulan(daftar_nama, daftar_efisiensi, daftar_qe)
    simpan_riwayat_perbandingan(daftar_nama, c0, ce, volume, massa, daftar_efisiensi, daftar_qe)
    st.success("Hasil dihitung dan disimpan ke Riwayat.")

def halaman_perbandingan():
    st.header("Perbandingan Adsorben")
    st.write("Rumus efisiensi: (C0 - Ce) / C0 x 100  (satuan %)")
    st.write("Rumus Qe: (C0 - Ce) x V / m  (satuan mg/g)")
    st.write("Edit tabel di bawah (C0, Ce dalam mg/L; V dalam L; m dalam gram). Baris bisa ditambah.")
    tabel_contoh = pd.read_csv("data_contoh/adsorben_contoh.csv")
    tabel_isian = st.data_editor(tabel_contoh, num_rows="dynamic", key="tabel_adsorben")
    if st.button("Bandingkan adsorben"):
        proses_perbandingan(tabel_isian)

# ---------------------------------------------------------------
# Halaman 4: Riwayat
# ---------------------------------------------------------------

def halaman_riwayat():
    st.header("Riwayat Perhitungan")
    tabel_riwayat = baca_riwayat()
    if len(tabel_riwayat) == 0:
        st.write("Belum ada riwayat. Lakukan perhitungan di menu lain dulu.")
    else:
        st.dataframe(tabel_riwayat)
        teks_csv = tabel_riwayat.to_csv(index=False)
        st.download_button("Download CSV", teks_csv, "riwayat_adsorplab.csv", "text/csv")

# ---------------------------------------------------------------
# Program utama: navigasi sidebar
# ---------------------------------------------------------------

st.title("AdsorpLab")
pilihan_menu = st.sidebar.radio(
    "Menu",
    ["Beranda", "Kalkulator Efisiensi", "Kalkulator Qe", "Perbandingan Adsorben", "Riwayat", "Tentang"],
)

if pilihan_menu == "Beranda":
    halaman_beranda()
elif pilihan_menu == "Kalkulator Efisiensi":
    halaman_efisiensi()
elif pilihan_menu == "Kalkulator Qe":
    halaman_qe()
elif pilihan_menu == "Perbandingan Adsorben":
    halaman_perbandingan()
elif pilihan_menu == "Riwayat":
    halaman_riwayat()
elif pilihan_menu == "Tentang":
    tampilkan_tentang()
