#Integrasi Mini Sistem
#Nama : Dodi
#Nim : 301250014
#Tanggal pembuatan : 04 Mei 2016

import os

data = []

# ======================
# UTIL
# ======================
def clear():
    os.system('cls')  # Windows

def pause():
    input("\nTekan Enter...")
    clear()

# ======================
# INPUT DATA
# ======================
def input_data():
    global data
    clear()
    print("INPUT DATA\n")

    try:
        n = int(input("Jumlah data: "))
        if n <= 0:
            print("Jumlah harus > 0!")
            pause()
            return

        data = []
        for i in range(n):
            angka = int(input(f"Data ke-{i+1}: "))
            data.append(angka)

        print("\nData berhasil disimpan!")

    except:
        print("Input harus angka!")

    pause()

# ======================
# TAMPILKAN DATA
# ======================
def tampilkan():
    clear()
    print("DATA\n")

    if data:
        print(data)
    else:
        print("Belum ada data!")

    pause()

# ======================
# SORTING (Bubble Sort)
# ======================
def sorting():
    clear()
    print("SORTING\n")

    if not data:
        print("Data kosong!")
        pause()
        return

    arr = data.copy()

    for i in range(len(arr)):
        for j in range(len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    print("Hasil:", arr)
    pause()

# ======================
# SEARCHING (Linear)
# ======================
def searching():
    clear()
    print("SEARCHING\n")

    if not data:
        print("Data kosong!")
        pause()
        return

    try:
        key = int(input("Cari angka: "))
        found = -1

        for i in range(len(data)):
            if data[i] == key:
                found = i
                break

        if found != -1:
            print(f"Ditemukan di index {found}")
        else:
            print("Tidak ditemukan!")

    except:
        print("Input harus angka!")

    pause()

# ======================
# MENU
# ======================
def menu():
    while True:
        clear()
        print("MENU")
        print("1. Input Data")
        print("2. Tampilkan Data")
        print("3. Sorting")
        print("4. Searching")
        print("5. Keluar")

        pilih = input("Pilih: ")

        if pilih == "1":
            input_data()
        elif pilih == "2":
            tampilkan()
        elif pilih == "3":
            sorting()
        elif pilih == "4":
            searching()
        elif pilih == "5":
            clear()
            print("Program selesai.")
            break
        else:
            print("Pilihan salah!")
            pause()

# ======================
# RUN
# ======================
menu()