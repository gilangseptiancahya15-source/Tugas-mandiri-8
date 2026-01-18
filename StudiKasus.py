# ==== Program Pengurutan & Pencarian Nilai Mahasiswa ====

# 1. Input nilai mahasiswa
nilai = []
for i in range(5):
    angka = int(input(f"Masukkan nilai ke-{i+1}: "))
    nilai.append(angka)

# 2. Bubble Sort (mengurutkan nilai)
for i in range(len(nilai) - 1):
    for j in range(len(nilai) - i - 1):
        if nilai[j] > nilai[j + 1]:
            nilai[j], nilai[j + 1] = nilai[j + 1], nilai[j]

print("\nData nilai setelah diurutkan:", nilai)

# 3. Linear Search (mencari nilai tertentu)
cari = int(input("Masukkan nilai yang ingin dicari: "))
found = False

for i in range(len(nilai)):
    if nilai[i] == cari:
        print(f"Nilai ditemukan pada indeks: {i}")
        found = True
        break

if not found:
    print("Nilai tidak ditemukan dalam daftar.")
