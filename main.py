from kalkulator import tambah, kurang, kali, bagi

print("=== KALKULATOR SEDERHANA ===")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = input("Pilih operasi (1-4): ")
if pilihan not in ["1", "2", "3", "4"]:
    print("Pilihan tidak valid!")
    exit()

try:
    a = float(input("Masukkan angka pertama: "))
    b = float(input("Masukkan angka kedua: "))
except ValueError:
    print("Input harus berupa angka!")
    exit()

if pilihan == "1":
    hasil = tambah(a, b)
elif pilihan == "2":
    hasil = kurang(a, b)
elif pilihan == "3":
    hasil = kali(a, b)
elif pilihan == "4":
    try:
        hasil = bagi(a, b)
    except ValueError as error:
        print(error)
        exit()
else:
    print("Pilihan tidak valid")
    exit()

print("Hasil perhitungan:", hasil)