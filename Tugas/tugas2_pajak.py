# Program Menghitung Gaji Bersih Setelah Dipotong Pajak 5%

# Input: masukkan gaji kotor
gaji_kotor = float(input("Masukkan gaji kotor: Rp "))

# Hitung pajak 5%
pajak = gaji_kotor * 5 / 100

# Hitung gaji bersih
gaji_bersih = gaji_kotor - pajak

# Output: tampilkan hasil
print("=============================")
print(f"Gaji Kotor   : Rp {gaji_kotor:,.0f}")
print(f"Pajak (5%)   : Rp {pajak:,.0f}")
print(f"Gaji Bersih  : Rp {gaji_bersih:,.0f}")
print("=============================")
