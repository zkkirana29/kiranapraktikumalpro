def buat_dan_tulis_file():
    nama_file = input("Masukkan Nama File: ")
    if not nama_file.endswith(".txt"):
        nama_file += ".txt"

    nama = input("Masukkan Namamu: ")
    nim = input("Masukkan NIM kamu: ")
    angkatan = input("Masukkan tahun angkatanmu: ")

    with open(nama_file, "w", encoding="utf-8") as file:
        file.write(f"Nama: {nama}\n")
        file.write(f"NIM: {nim}\n")
        file.write(f"Angkatan: {angkatan}\n")

    print("\nFile Berhasil Dibuat\n")


def baca_file():
    nama_file = input("Masukkan Nama File: ")
    if not nama_file.endswith(".txt"):
        nama_file += ".txt"

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            print()
            print(file.read().strip())
            print()
    except FileNotFoundError:
        print("\nFile tidak ditemukan.\n")


def tambah_text_file():
    nama_file = input("Masukkan Nama File: ")
    if not nama_file.endswith(".txt"):
        nama_file += ".txt"

    nama_sahabat = input("Masukkan Nama Sahabatmu: ")
    catatan = input("Masukkan Catatan Tambahan kamu: ")

    try:
        with open(nama_file, "a", encoding="utf-8") as file:
            file.write(f"Nama Sahabat: {nama_sahabat}\n")
            file.write(f"Catatan: {catatan}\n")

        print("\nData Berhasil Ditambahkan\n")
    except FileNotFoundError:
        print("\nFile tidak ditemukan.\n")


def jalankan_program():
    while True:
        print("===== Program File Handling =====")
        print("1. Membuat dan Menulis File")
        print("2. Membaca File")
        print("3. Menambahkan Text Pada File")
        print("4. Keluar Dari Program\n")

        pilihan = input("Masukkan Pilihan Berupa Angka (1/2/3/4): ").strip()

        if pilihan == "1":
            buat_dan_tulis_file()
        elif pilihan == "2":
            baca_file()
        elif pilihan == "3":
            tambah_text_file()
        elif pilihan == "4":
            print("Terima Kasih Sudah Menggunakan Program Saya")
            break
        else:
            print("\nPilihan tidak valid, silakan masukkan angka 1 sampai 4.\n")


jalankan_program()
