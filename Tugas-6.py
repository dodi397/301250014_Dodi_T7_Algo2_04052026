#Implementasi Sorting
#Nama : Dodi
#Nim : 301250014
#Tanggal pembuatan : 04 Mei 2016

import os

def clear():
    os.system('cls')

clear()

data = [12, 7, 25, 3, 19, 8, 30, 5, 14, 22, 9, 1, 18, 27, 6, 11, 20, 4, 16, 10]

# ======================
# BUBBLE SORT
# ======================
def bubble_sort(data):
    arr = data.copy()
    n = len(arr)
    perbandingan = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            perbandingan += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr, perbandingan

# ======================
# INSERTION SORT
# ======================
def insertion_sort(data):
    arr = data.copy()
    perbandingan = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            perbandingan += 1
            arr[j + 1] = arr[j]
            j -= 1

        perbandingan += 1
        arr[j + 1] = key

    return arr, perbandingan

# ======================
# MAIN
# ======================
hasil1, banding1 = bubble_sort(data)
print("Bubble Sort:", hasil1)
print("Jumlah perbandingan:", banding1)

hasil2, banding2 = insertion_sort(data)
print("\nInsertion Sort:", hasil2)
print("Jumlah perbandingan:", banding2)