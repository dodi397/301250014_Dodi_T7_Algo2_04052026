#Implementasi Searching
#Nama : Dodi
#Nim : 301250014
#Tanggal pembuatan : 04 Mei 2016

import os

def clear():
    os.system('cls')

clear()

# Data minimal 20 elemen
data = [12, 7, 25, 3, 19, 8, 30, 5, 14, 22, 9, 1, 18, 27, 6, 11, 20, 4, 16, 10]

# ======================
# LINEAR SEARCH
# ======================
def linear_search(data, key):
    langkah = 0
    for i in range(len(data)):
        langkah += 1
        if data[i] == key:
            return i, langkah
    return -1, langkah

# ======================
# BINARY SEARCH
# ======================
def binary_search(data, key):
    low = 0
    high = len(data) - 1
    langkah = 0

    while low <= high:
        langkah += 1
        mid = (low + high) // 2

        if data[mid] == key:
            return mid, langkah
        elif data[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1, langkah

# ======================
# MAIN
# ======================
key = int(input("Masukkan angka yang dicari: "))

# Linear
idx1, langkah1 = linear_search(data, key)
print("Linear Search -> Index:", idx1, "| Langkah:", langkah1)

# Binary (harus di-sort dulu)
data_sorted = sorted(data)
idx2, langkah2 = binary_search(data_sorted, key)
print("Binary Search -> Index:", idx2, "| Langkah:", langkah2)