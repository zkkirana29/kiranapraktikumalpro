def pangkat_rekursif(base, power):
    if power == 0:
        return 1
    if power < 0:
        return 1 / pangkat_rekursif(base, -power)
    return base * pangkat_rekursif(base, power - 1)


def jalankan_program():
    print("Ini merupakan program pemangkatan negatif dan positif, tekan enter untuk berhenti")
    input_angka = input("Masukkan Angka: ")

    if input_angka == "":
        print("Program Selesai")
        return

    base = float(input_angka)
    if base.is_integer():
        base = int(base)

    power = int(input("Masukkan Pangkatnya: "))
    hasil = pangkat_rekursif(base, power)
    if isinstance(hasil, float) and hasil.is_integer():
        hasil = int(hasil)

    print("Hasilnya adalah:", hasil)
    print()
    jalankan_program()


jalankan_program()
