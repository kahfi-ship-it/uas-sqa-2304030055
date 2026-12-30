
from kalkulator import tambah, kurang, kali, bagi

while True:
    print("\n=== KALKULATOR SEDERHANA ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")

    pilihan = input("Pilih operasi (1-5): ")

    if pilihan == "5":
        print("Terima kasih telah menggunakan kalkulator!")
        break

    if pilihan not in ["1", "2", "3", "4"]:
        print("Pilihan tidak valid!")
        continue

    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
    except ValueError:
        print("Input harus berupa angka!")
        continue

    try:
        if pilihan == "1":
            hasil = tambah(a, b)
        elif pilihan == "2":
            hasil = kurang(a, b)
        elif pilihan == "3":
            hasil = kali(a, b)
        else:
            hasil = bagi(a, b)

        print("Hasil perhitungan:", hasil)

    except ValueError as error:
        print(error)
