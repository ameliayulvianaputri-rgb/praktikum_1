mahasiswa = []

def tampilkan_data():
    if len(mahasiswa) == 0:
        print("\nData masih kosong!")
    else:
        print("\Daftar Mahasiswa:")
        for i, mhs in enumerate(mahasiswa, start=1):
            print(f"{i}. Nama: {mhs['nama']}, Nilai: {mhs['nilai']}")

def tambah_data():
    nama = input("masukkan nama mahasiswa: ")
    nilai = int(input("masukkan nilai mahasiswa: "))
    data = {
        "nama": nama,
        "nilai": nilai
    }
    mahasiswa.append(data)
    print("data berhasil ditambahkan!")

def hapus_data():
    tampilkan_data()
    if len(mahasiswa) > 0:
        index = int(input("pilih nomor yang akan dihapus: "))- 1

        if 0 <= index < len(mahasiswa):
            mahasiswa.pop(index)
            print("data berhasil dihapus!")
        else:
            print("index tidak valid!")


def cari_mahasiswa():
    keyword = input("masukkan nama yang dicari: ").lower()
    ditemukan = False

    for mhs in mahasiswa:
        if keyword in mhs['nama'].lower():
            print(f"ditemukan: {mhs['nama']} dengan nilai {mhs['nilai']}")
            ditemukan = True

    if not ditemukan:
        print("data tidak ditemukan!")

def rata_rata_nilai():
    if len(mahasiswa) ==0:
        print("belum ada data.")
    else:
        total = 0
        for mhs in mahasiswa:
            total += mhs['nilai']

        rata = total / len(mahasiswa)
        print(f"rata-rata nilai: {rata:.2f}")


while True:
    print("\n=== MENNU ===")
    print("1. tampilkan data")
    print("2. tambah data")
    print("3. hapus data")
    print("4. cari mahasiswa")
    print("5. hitung rata-rata nilai")
    print("6. keluar")

    pilihan = input("pilih menu (1-6): ")
    if pilihan == "1":
        tampilkan_data()
    elif pilihan == "2":
        tambah_data()
    elif pilihan == "3":
        hapus_data()
    elif pilihan == "4":
        cari_mahasiswa()
    elif pilihan == "5":
        rata_rata_nilai()
    elif pilihan == "6":
        print("program selesai.")
        break
    else:
        print("pilihan tidak valid!")
