# Nama  : Aqhuyn Defnisa Ramadhan
# NIM   : 22615086
# Kelas : C
# Soal 3 - Rekap Nilai Praktikum

data = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]   # Uji A
# data = [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)] # Uji B

print("Nama  : Aqhuyn Defnisa Ramadhan")
print("NIM   : 22615086")
print("Kelas : C\n")

total = 0
print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>8}")

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total += akhir
    print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>8.2f}")

rata = total / len(data)
print(f"\nRata-rata nilai akhir kelas: {rata:.2f}")