# Nama  : Aqhuyn Defnisa Ramadhan
# NIM   : 22615086
# Kelas : C
# Soal 2 - Nota Pembelian Paket Praktikum

# Data uji: B
produk = ("Paket sensor", 37500.50)
jumlah = 4

nama, harga = produk

# Validasi: harga tidak negatif, jumlah positif
if harga < 0 or jumlah <= 0:
    print("Input tidak valid: harga tidak boleh negatif dan jumlah harus positif.")
else:
    subtotal = harga * jumlah

    # Satu if-else untuk diskon
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    print("=" * 36)
    print("Nama  : Aqhuyn Defnisa Ramadhan")
    print("NIM   : 22615086")
    print("Kelas : C")
    print("=" * 36)
    print(f"{'Paket':<10}: {nama:<20}")
    print(f"{'Jumlah':<10}: {jumlah:>20}")
    print(f"{'Harga':<10}: {harga:>20,.2f}")
    print(f"{'Subtotal':<10}: {subtotal:>20,.2f}")
    print(f"{'Diskon':<10}: {diskon:>20,.2f}")
    print(f"{'Bayar':<10}: {bayar:>20,.2f}")
    print("=" * 36)