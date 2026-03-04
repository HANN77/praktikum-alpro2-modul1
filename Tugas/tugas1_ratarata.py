# Program Menghitung Nilai Rata-Rata 😂😂😂😂😂

n = int(input("Masukkan jumlah angka: "))
total = 0
for i in range(1, n + 1):
    angka = float(input("Masukkan angka ke-" + str(i) + ": "))
    total = total + angka 
rata_rata = total / n
print("Total semua angka   :", total)
print("Jumlah data         :", n)
print("Nilai rata-rata     :", rata_rata)