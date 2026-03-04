# Program Pengulangan Menggunakan WHILE
# Menampilkan angka 1-15 dan menghitung totalnya
# ================================================

total = 0  # variabel untuk menyimpan total
i = 1      # variabel penghitung dimulai dari 1

print("Pengulangan menggunakan WHILE:")
print("-------------------------------")

while i <= 15:          # selama i kurang dari atau sama dengan 15
    print(i)
    total = total + i   # menambahkan nilai i ke total
    i = i + 1           # menambah i dengan 1

print("-------------------------------")
print("Total dari angka 1-15 =", total)
