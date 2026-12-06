 #kirana azzahra kinanti wk
#modul 7


def cek_prima(angka):
    if angka <2:
        return False
    for i in range (2, angka):
        if angka % i == 0:
            return False
        return True

def cek_bilangan():
    angka = int(input("Masukan angka: "))
    if cek_prima(angka):
        print(f"{angka} adalah bilangan prima")
    else:
        print(f"{angka} bukanlah bilangan prima")

cek_bilangan()
        
    

#kirana azzahra
#modul 8

