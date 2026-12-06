def tentukan_akhiran(angka):
    if angka % 10 == 1:
        akhiran = "st"
    elif angka % 10 == 2:
        akhiran = "nd"
    elif angka % 10 == 3:
        akhiran = "rd"
    else:
        akhiran = "th"
    return angka, akhiran


def jalankan_program():
    print("Ordinal Number")
    print("ketik 0 untuk menghentikan program")

    while True:
        angka = int(input("masukkan angka: "))

        if angka == 0:
            print("terima kasih telah menggunakan program saya")
            break

        hasil = tentukan_akhiran(angka)
        print(hasil)


jalankan_program()
