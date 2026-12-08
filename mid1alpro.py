# Nama : AQHUYN DEFNISA RAMADHAN
# NIM  : 22615086
# Kelas: STI-C
# Soal 1 - Kartu Peserta Praktikum

def buat_kartu(nama, nim, kelas):
    # Hapus spasi di awal/akhir, lalu ubah huruf
    nama = nama.strip().title()
    kelas = kelas.strip().upper()

    # Ambil 3 karakter terakhir dari NIM
    tiga_terakhir = nim[len(nim) - 3:]

    # Buat kode peserta
    kode = kelas + "-" + tiga_terakhir

    # Tampilkan hasil
    print("Nama  :", nama)
    print("NIM   :", nim)
    print("Kelas :", kelas)
    print("Kode  :", kode)
    print()


# Data uji A
print("=== Uji A ===")
buat_kartu("  aqhuyn defnisa ramadhan  ", "22615086", " sti-c ")

# Data uji B
print("=== Uji B ===")
buat_kartu("  bUDI santoso  ", "024012", " sti-c ")