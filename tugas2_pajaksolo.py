while True:
    kotor = int(input("Masukan Gaji kotor : "))
    pajak = kotor * 5/100
    bersih = kotor - pajak

    print("============================")
    print("Gaji kotor  : ", kotor)
    print("Pajak       : ", pajak)
    print("Gaji bersih : ", bersih)
    print("============================")

    ulang = input("Hitung lagi? (y/n): ")
    if ulang != "y":
        print("Terima kasih!")
        break