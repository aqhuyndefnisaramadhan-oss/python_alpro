# ==========================================
# Nama  : Aqhuyn Defnisa Ramadhan
# NIM   : 22615086
# Kelas : C
# Soal 5 - Arsip Peserta Praktikum
# ==========================================

def arsip_peserta(peserta_awal, peserta_baru):
    nama_file = "peserta_praktikum.txt"

    # 1. Susun teks awal: satu nama per baris, ada newline setelah nama terakhir
    teks_awal = "\n".join(peserta_awal) + "\n"

    # 2. Tulis teks awal ke file (mode 'w'), file otomatis tertutup oleh with
    with open(nama_file, "w", encoding="utf-8") as file:
        file.write(teks_awal)

    # 3. Tambahkan peserta baru (mode 'a')
    with open(nama_file, "a", encoding="utf-8") as file:
        file.write(peserta_baru + "\n")

    # 4. Baca seluruh isi file (mode 'r') dan tampilkan
    with open(nama_file, "r", encoding="utf-8") as file:
        isi = file.read()

    print(isi)


# ---------- Data uji A ----------
print("Uji A")
arsip_peserta(["Ayu", "Budi", "Citra"], "Dinda")

# ---------- Data uji B ----------
print("Uji B")
arsip_peserta(["Eko", "Fani", "Gilang"], "Hana")