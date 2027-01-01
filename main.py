from operasi import tambah, kurang

print("=== Kalkulator Sederhana ===")
print("1. Tambah | 2. Kurang")
pilih = input("Pilih (1/2): ")
a = float(input("Angka 1: "))
b = float(input("Angka 2: "))

if pilih == "1":
    print("Hasil:", tambah(a, b))
elif pilih == "2":
    print("Hasil:", kurang(a, b))
else:
    print("Pilihan tidak valid")