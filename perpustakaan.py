from dataclasses import dataclass


@dataclass
class Buku:
    kode : str
    judul:str
    tahun: int
    peminjam: str = ""     # kosong = tersedia

class Stack:
    def __init__(self, mask):
        self.mask = mask
        self.data = [None] * mask
        self.top  = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.mask - 1

    def size(self):
        return self.top + 1

    def peek(self):
        return None if self.is_empty() else self.data[self.top]

    def push(self, x):
        if self.is_full():
            print("Overflow: riwayat terlama dibuang.")
            for i in range(self.top):
                self.data[i] = self.data[i + 1]
            self.top -= 1
        self.top += 1
        self.data[self.top] = x

    def pop(self):
        if self.is_empty():
            return None
        x = self.data[self.top]
        self.data[self.top] = None
        self.top -= 1   
        return x

class Queue:
    def __init__(self, mask):
        self.mask = mask
        self.data = [None] * mask
        self.front = 0
        self.rear = -1
        self.jumlah = 0
    
    def is_empty(self):
        return self.jumlah == 0

    def is_full(self):
        return self.jumlah == self.mask

    def size(self):
        return self.jumlah

    def peek(self):
        return None if self.is_empty() else self.data[self.front]

    def enqueue(self, x):
        if self.is_full():
            print("Overflow: antrian penuh.")
            return
        self.rear = (self.rear + 1) % self.mask
        self.data[self.rear] = x
        self.jumlah += 1
        return True

    def dequeue(self):
        if self.is_empty():
            print("Underflow: antrian kosong.")
            return None
        x = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.mask
        self.jumlah -= 1
        return x

# SEARCHING
def sequential_search(data, n, kode):
    langkah = 0
    for i in range(n):
        langkah += 1
        if data[i].kode == kode:
            return i, langkah
    return -1, langkah

def binary_search(data, n, kode):
    kiri, kanan, langkah = 0, n-1, 0
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        langkah += 1
        if data[tengah].kode == kode:
            return tengah, langkah
        elif data[tengah].kode < kode:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1, langkah

def cetak_putaran(ke, data, n):
    print(f"Putaran {ke}: ","".join(data[i].kode for i in range(n)))

#SORTING
def bubble_sort(data, n, kunci, jejak=False):
    banding = tukar = 0
    for i in range(n-1):
        ada_tukar = False
        for j in range(n-1-i):
            banding += 1
            if kunci(data[j]) > kunci(data[j+1]):
                data[j], data[j+1] = data[j+1], data[j]
                tukar += 1
                ada_tukar = True
        if jejak:
            cetak_putaran(i+1, data, n)
        if not ada_tukar:
            break
    return banding, tukar

def selection_sort(data, n, kunci, jejak=False):
    banding = tukar = 0
    for i in range(n-1):
        min_idx = i
        for j in range(i+1, n):
            banding += 1
            if kunci(data[j]) < kunci(data[min_idx]):
                min_idx = j
        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            tukar += 1
        if jejak:
            cetak_putaran(i+1, data, n)
    return banding, tukar

def insertion_sort(data, n, kunci, jejak=False):
    banding = geser = 0
    for i in range(1, n):
        sisip = data[i]
        j = i - 1
        while j >= 0:
            banding += 1
            if kunci(data[j]) <= kunci(sisip):
                break
            data[j + 1] = data[j]
            geser += 1
            j -= 1
        data[j + 1] = sisip
        if jejak:
            cetak_putaran(i, data, n)
    return banding, geser

# Data Buku
Maks = 30
buku = [None] * Maks
awal = [("B7", "The Secret of Secrets", 2025),
    ("B2", "3726 MDPL", 2024),
    ("B11", "The Let Them Theory", 2024),
    ("B1", "Laut Bercerita", 2017),
    ("B15", "Makanya Mikir!", 2025),
    ("B4", "Seporsi Mie Ayam Sebelum Mati", 2024),
    ("B9", "Everything Is Tuberculosis", 2025),
    ("B3", "Pareidolia", 2026),
    ("B13", "Langit Mengambil", 2026),
    ("B5", "Sang Eksekutor", 2026),
    ("B10", "Yesteryear", 2026),
    ("B6", "Setelah Melompat Aku Ingin Hidup", 2025),
    ("B14", "The Calamity Club", 2026),
    ("B8", "Sisi Tergelap Surga", 2025),
    ("B12", "Dream Notes: Kilau & Gadang", 2025),]
n = 0
for k, j, t in awal:
    buku[n] = Buku(k, j, t)
    n += 1

antrean = Queue(10)
riwayat = Stack(20)


def cari_buku(kode):
    i, _ = sequential_search(buku, n, kode)
    return buku [i] if i != -1 else None

def tampilkan():
    print(f"\n{'Kode':<7} {'Judul':<30} {'Tahun':<7} {'Status'}")
    for i in range(n):  
        b = buku[i]
        status = f"Dipinjam {b.peminjam}" if b.peminjam else "Tersedia"
        print(f"{b.kode:<7} {b.judul:<30} {b.tahun:<7} {status}")

def tambah_buku():
    global n
    if n >= Maks:
        print("Rak penuh.")
        return
    kode = input("Kode : ").strip().upper()
    if not kode or cari_buku(kode):
        print("Kode kosong atau sudah dipakai.")
        return
    judul = input("Judul : ").strip()
    tahun = input("Tahun : ").strip()
    if not judul or not tahun.isdigit():
        print("Judul atau tahun tidak valid.")
        return
    buku[n] = Buku(kode, judul, int(tahun))
    n += 1
    print("Buku ditambahkan.")

def cari ():
    if n == 0:
        print("Belum ada buku.")
        return
    
    pilih = input("Cari berdasarkan 1) Kode 2) Judul : ")
    if pilih == "1":
        kode = input("Kode:").strip().upper()
        i, langkah = sequential_search(buku, n, kode)
        urut = buku[:n]
        insertion_sort(urut, n, lambda b: b.kode)
        _, langkah_bin = binary_search(urut, n, kode)
        print(buku[i] if i != -1 else "Buku tidak ditemukan.")
        print(f"Langkah sequential: {langkah}, binary: {langkah_bin}")
    elif pilih == "2":
        kata = input("Judul (boleh sebagian):").strip().lower()
        ketemu = 0
        for i in range(n):
            if kata in buku[i].judul.lower():
                print(buku[i])
                ketemu += 1
        print(f"{ketemu} buku ditemukan.")
    else:
        print("Pilihan tidak ada.")



def urutan():
    kunci = {"1": lambda b: b.kode, "2": lambda b: b.judul.lower(),
            "3": lambda b: b.tahun}
    algo = {"1": bubble_sort, "2": selection_sort, "3": insertion_sort}
    k = input("Urut menurut 1) Kode 2) Judul 3) Tahun : ")
    a = input("Algoritma 1) Bubble 2) Selection 3) Insertion : ")
    if k not in kunci or a not in algo:
        print("Pilihan tidak ada.")
        return
    print("\nPerbandingan pada data yang sama (banding/tukar-geser):")
    for nomor in algo:
        banding, tukar = algo[nomor](buku[:n], n, kunci[k])
        print(f"{algo[nomor].__name__:15} {banding}/{tukar}")
    algo[a](buku, n, kunci[k], jejak=True)
    tampilkan()

def jejak_struktur():
        print("Queue:", antrean.data, "front=", antrean.front, "rear=", antrean.rear)
        print("Stack:", riwayat.data[:riwayat.size()], "top=", riwayat.top)

def ajukan_pinjaman():
        nama = input("Nama peminjam:").strip()
        kode = input("Kode buku:").strip().upper()
        b = cari_buku(kode)
        if not nama or not b:
            print("Nama atau kode tidak valid.")
            return 
        
        if not b.peminjam:
            b.peminjam = nama
            riwayat.push(("Pinjam", b.kode, nama))
            print(f"Berhasil! '{b.judul}' ({b.kode}) sekarang dipinjam oleh {b.peminjam}.")
            return
        
        if antrean.enqueue ((nama,kode)):
            print(f"Buku '{b.judul}' ({b.kode}) sedang dipinjam oleh {b.peminjam}. "
            f"{nama} masuk antrean nomor {antrean.jumlah}.")
        else:
            print("Antrean penuh.")

def proses_antrean():
    data = antrean.peek()     
    if data is None:
        print("Antrian kosong")
        return

    nama, kode = data
    b = cari_buku(kode)
    if not b:
        antrean.dequeue()     
        print(f"Buku dengan kode {kode} tidak ditemukan.")
        return

    if b.peminjam:
        print(f"Belum bisa diproses: '{b.judul}' ({b.kode}) masih dipinjam oleh {b.peminjam}. "
            f"Giliran {nama} tetap menunggu di antrean.")
        return

    antrean.dequeue()         
    b.peminjam = nama
    riwayat.push(("Pinjam", b.kode, nama))
    print(f"Berhasil! '{b.judul}' ({b.kode}) sekarang dipinjam oleh {b.peminjam}.")

def kembalikan():
        b = cari_buku(input("Kode buku:").strip().upper())
        if not b or not b.peminjam:
            print("Buku tidak ada atau tidak sedang dipinjam.")
            return
        riwayat.push(("Kembali", b.kode, b.peminjam))
        b.peminjam = ""
        print("Buku dikembalikan.")

def undo():
    data = riwayat.pop()
    if data is None:
        print("Belum ada transaksi.")
        return
    jenis, kode, nama = data
    cari_buku(kode).peminjam = "" if jenis == "Pinjam" else nama
    print(f"Dibatalkan: {jenis} {kode} oleh {nama}.")

def lihat_antrean_riwayat():
    print("\nAntrean (depan ke belakang):")
    for i in range (antrean.jumlah):
        nama, kode = antrean.data[(antrean.front + i) % antrean.mask]
        print(f" {i + 1}. {nama} - {kode}")
    print ("Riwayat (terbaru di atas):")
    for i in range(riwayat.top, -1, -1):
        print(" ", *riwayat.data[i])

def main():
    menu = [("Daftar Buku", tampilkan),
            ("Tambah Buku", tambah_buku),
            ("Cari Buku", cari),
            ("Urutkan Buku", urutan),
            ("Ajukan Peminjaman", ajukan_pinjaman),
            ("Proses Antrean", proses_antrean),
            ("Kembalikan Buku", kembalikan),
            ("Batalkan Transaksi Terakhir", undo),
            ("Lihat Antrean dan Riwayat", lihat_antrean_riwayat)]
    while True :
        print("\n=== PERPUSTAKAAN ===")
        for i in range(len(menu)):
            print(f"{i + 1}. {menu[i][0]}")
        print("0. keluar")
        p = input("Pilih: ").strip()
        if p == "0":
            break
        if p.isdecimal() and 1 <= int(p) <= len(menu):
            menu[int(p) - 1][1]()
            if int(p) >= 5:
                jejak_struktur()
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()



                              



          




