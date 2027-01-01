from operasi import tambah, kurang, kali, bagi

print("=== Kalkulator Sederhana ===")
print("1. Tambah | 2. Kurang | 3. Kali | 4. Bagi")
pilih = input("Pilih (1-4): ")

try:
    a = float(input("Angka 1: "))
    b = float(input("Angka 2: "))
except ValueError:
    print("Error: input harus berupa angka")
    exit()

if pilih == "1":
    print("Hasil:", tambah(a, b))
elif pilih == "2":
    print("Hasil:", kurang(a, b))
elif pilih == "3":
    print("Hasil:", kali(a, b))
elif pilih == "4":
    print("Hasil:", bagi(a, b))
else:
    print("Pilihan tidak valid")