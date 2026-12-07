#kirana azzahra kinanti wk
#065002600043
#modul 9



def tulis_biodata():
    nama = input("Masukkan Nama mu: ")
    umur = input("Masukkan Umur mu: ")
    alamat = input("Masukkan Alamatmu: ")
    email = input("Masukkan Emailmu: ")
    doswal = input("Masukkan Dosen Walimu: ")

    with open("Biodata.txt", "w") as file:
        file.write(f"Nama: {nama}\n")
        file.write(f"Umur: {umur}\n")
        file.write(f"Alamat: {alamat}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Dosen Wali: {doswal}\n")

def baca_biodata():
    print("\nBerikut Ini Data Kamu")
    with open("Biodata.txt", "r") as file:
        print(file.read())

tulis_biodata()
baca_biodata()
