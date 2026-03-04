# Program Pengulangan Menggunakan DO-WHILE
# Menampilkan angka 1-15 dan menghitung totalnya
# ================================================
# Catatan: Python tidak memiliki do-while secara langsung,
# jadi kita simulasikan menggunakan while True + break

total = 0  # variabel untuk menyimpan total
i = 1      # variabel penghitung dimulai dari 1

print("Pengulangan menggunakan DO-WHILE:")
print("----------------------------------")

while True:             # loop akan berjalan terus
    print(i)
    total = total + i   # menambahkan nilai i ke total
    i = i + 1           # menambah i dengan 1
    if i > 15:          # jika i sudah lebih dari 15, hentikan loop
        break

print("----------------------------------")
print("Total dari angka 1-15 =", total)
