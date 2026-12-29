# tentang.py
# Halaman "Tentang AdsorpLab": info pembuat, definisi, dan fungsi aplikasi.
import streamlit as st

# ====== EDIT DATA DI SINI SAJA ======
DAFTAR_PEMBUAT = [
    "Abdul Malik Karim Amrullah",
    "Abiyyu Ghafara Rahman",
    "Ahmad Faisal Rahman",
    "Aisyah Nuraini",
    "Alfanza Junarli",
    "Muhammad Irsyad",
]
PROGRAM_STUDI = "D4 Nanoteknologi Pangan"
MATA_KULIAH = "Logika Pemrograman Komputer"
TAHUN = "2026"
# ====================================


def tampilkan_tentang():
    st.title("Tentang AdsorpLab")

    st.subheader("Pembuat")
    for nama in DAFTAR_PEMBUAT:
        st.write("- " + nama)
    st.write(f"**Program Studi:** {PROGRAM_STUDI}")
    st.write(f"**Mata Kuliah:** {MATA_KULIAH}")
    st.write(f"**Tahun:** {TAHUN}")

    st.subheader("Definisi AdsorpLab")
    st.write(
        "AdsorpLab adalah aplikasi web sederhana berbasis Python dan Streamlit "
        "untuk membantu mengevaluasi efektivitas proses adsorpsi suatu material. "
        "Adsorpsi adalah proses menempelnya zat (adsorbat) pada permukaan material "
        "padat (adsorben)."
    )

    st.subheader("Fungsi dan Kegunaan")
    st.write("AdsorpLab membantu pengguna untuk:")
    st.markdown(
        """
- Menghitung efisiensi adsorpsi
- Menghitung kapasitas adsorpsi (Qe)
- Membandingkan efektivitas beberapa adsorben
- Menyimpan dan melihat riwayat hasil perhitungan
"""
    )

    st.subheader("Teknologi yang Digunakan")
    st.write("Python, Streamlit, Pandas, NumPy, SciPy, Matplotlib, dan GitHub.")

    st.info("Aplikasi ini dibuat untuk keperluan pembelajaran dan project mata kuliah.")
