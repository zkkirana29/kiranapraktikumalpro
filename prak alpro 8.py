#kirana
#modul 8



def penjumlahan(jumlah, angka,total):
    if angka <= jumlah:
        bilangan = int(input("masukkan bilangan ke-{}: ".format(angka)))
        total = total + bilangan
        angka = angka + 1
        return penjumlahan(jumlah,angka,total)
    else:
        return total

masukan = int(input("masukkan jumlah: "))
hasil = penjumlahan(masukan, 1, 0)

print("hasil dari penjumlahan adalah:", hasil)
