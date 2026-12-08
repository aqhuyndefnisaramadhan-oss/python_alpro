# Nama  : Aqhuyn Defnisa Ramadhan
# NIM   : 22615086
# Kelas : C

# Masukan
antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

# Proses sesuai flowchart
antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

# Keluaran
print("Dilayani        :", dilayani)
print("Sisa antrean    :", antrean)
print("Jumlah tersisa  :", len(antrean))
print("Dua terdepan    :", antrean[:2])