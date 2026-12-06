


def recursive_bubble_sort(arr, n=None):
    if n is None:
        n = len(arr)

    if n <= 1:
        return arr

    swapped = False
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swapped = True

    if not swapped:
        return arr

    return recursive_bubble_sort(arr, n - 1)


data = [64, 34, 25, 12, 22, 11, 90]
print("Data sebelum diurutkan :", data)

sorted_data = recursive_bubble_sort(data.copy())
print("Data setelah diurutkan :", sorted_data)        
        


    
