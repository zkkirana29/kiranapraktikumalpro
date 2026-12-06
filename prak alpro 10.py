#kirana azzahra kinanti wk
#065002600043


def bubble_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

def binary_search(data, target):
    low = 0
    high = len(data) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1  

list_acak = [42, 15, 8, 23, 4, 16]
target_cari = 42

print("List awal (acak):", list_acak)

list_terurut = bubble_sort(list_acak)
print("List setelah diurutkan:", list_terurut)

hasil_indeks = binary_search(list_terurut, target_cari)

if hasil_indeks != -1:
    print(f"Elemen {target_cari} ditemukan pada indeks ke-{hasil_indeks}.")
else:
    print(f"Elemen {target_cari} tidak ditemukan dalam list.")
