# Program Pengulangan Menggunakan FOR
# Menampilkan angka 1-15 dan menghitung totalnya
# ================================================

total = 0  # variabel untuk menyimpan total

print("Pengulangan menggunakan FOR:")
print("-----------------------------")

for i in range(1, 16):  # range(1, 16) menghasilkan angka 1 sampai 15
    print(i)
    total = total + i    # menambahkan nilai i ke total

print("-----------------------------")
print("Total dari angka 1-15 =", total)
