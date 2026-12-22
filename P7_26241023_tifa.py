nama = input("Masukkan nama: ").strip()
nim = input("Masukkan NIM : ").strip()

print("\n======= MANIPULASI STRING =======")

# 1. Nama huruf kapital semua
print("Nama Kapital :", nama.upper())

# 2. Nama dengan title()
print("Nama Title   :", nama.title())

# 3. Panjang nama
print("Panjang Nama :", len(nama))

# 4. Huruf pertama dan terakhir nama
print("Huruf Awal   :", nama[0])
print("Huruf Akhir  :", nama[-1])

# 5. Dua karakter awal dan akhir NIM
print("Awal NIM     :", nim[:2])
print("Akhir NIM    :", nim[-2:])

# 6. NIM diulang dua kali
print("NIM Diulang  :", nim * 2)

print("=================================")