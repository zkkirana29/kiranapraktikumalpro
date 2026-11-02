


total = 0 
 
while True: 
    umur = input("masukkan umur: ") 
 
    if umur == "": 
        break 
 
    umur = int(umur) 
 
    if umur <= 2: 
        print("Gratis") 
        harga = 0 
    elif umur <= 12: 
        harga = 14 
        print("Harga $14.00") 
    elif umur >= 65: 
        harga = 18 
        print("Harga $18.00") 
    else: 
        harga = 23 
        print("Harga $23.00") 
 
    total += harga 
    print(f"Running total: {total:.2f}") 
 
uang = float(input("masukkan jumlah uang: ")) 
 
kembalian = uang - total 
 
if kembalian >= 0: 
    print(f"Running kembalian: {kembalian:.2f}") 
else: 
    print(f"Uang kurang: {-kembalian:.2f}")
