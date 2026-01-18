print("1.program pencarian elemen dalam list (Linear Search)")
data = [12, 5, 9, 21, 30]
cari = int(input("Masukkan angka yang dicari: "))

found = False
for i in range(len(data)):
    if data[i] == cari:
        print(f"Angka ditemukan pada indeks {i}")
        found = True
        break

if not found:
    print("Angka tidak ditemukan")

print("\n")
print("2.Program pengurutan input pengguna (Bubble Sort)")
n = int(input("Masukkan jumlah data: "))
data = []

for i in range(n):
    angka = int(input(f"Data ke-{i+1}: "))
    data.append(angka)

# Bubble Sort
for i in range(len(data) - 1):
    for j in range(len(data) - i - 1):
        if data[j] > data[j+1]:
            data[j], data[j+1] = data[j+1], data[j]

print("Data setelah diurutkan:", data)

print("\n")
print("3.Modifikasi: pencarian dilakukan setelah pengurutan")
# --- Input data ---
n = int(input("Masukkan jumlah data: "))
data = []
for i in range(n):
    data.append(int(input(f"Data ke-{i+1}: ")))

# --- Bubble Sort ---
for i in range(len(data) - 1):
    for j in range(len(data) - i - 1):
        if data[j] > data[j + 1]:
            data[j], data[j + 1] = data[j + 1], data[j]

print("Data terurut:", data)

# --- Linear Search ---
cari = int(input("Masukkan angka yang dicari: "))
found = False

for i in range(len(data)):
    if data[i] == cari:
        print(f"Angka {cari} ditemukan pada indeks {i}")
        found = True
        break

if not found:
    print("Angka tidak ditemukan.")
