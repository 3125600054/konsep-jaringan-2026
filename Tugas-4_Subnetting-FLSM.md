# Tugas 4 - Subnetting FLSM

> **Nama:** Muhammad Elvathar Ramadhanovic  
> **NRP:** 3125600054  
> **Kelas:** 2 D4 Teknik Informatika B  
> **Prodi:** S.Tr. Teknik Informatika  
> **Mata Kuliah:** Konsep Jaringan  
> **Dosen:** Dr. Ferry Astika Saputra, ST, M.Sc.  
> **Institusi:** Politeknik Elektronika Negeri Surabaya  
> **Tahun:** 2026

---

## A. Soal

1. Teori CIDR, bit borrowing, subnet-zero, FLSM.
2. 4 kasus subnetting:
   - 192.168.1.0/24 jadi 4 subnet
   - 132.10.0.0/16 jadi 10 subnet
   - 17.8.0.0/16 jadi 4 subnet
   - 8.32.0.0/12 jadi 6 subnet
3. Prefix baru, mask, network, usable range, broadcast, jumlah host.
4. Validasi desain topologi deskripsi.

---

## B. Jawaban

### 1. Teori

**CIDR:** Pengalamatan tanpa kelas notasi /n fleksibel gantikan classful A/B/C agar hemat alamat dan routing efisien via supernetting.

**Bit Borrowing:** Pinjam bit host untuk subnet. Jumlah subnet=2^n n bit pinjam. Host per subnet=2^(32-prefix baru)-2.

**Subnet-Zero:** Aturan lama larang subnet pertama semua 0 dan terakhir semua 1. Sejak ip subnet-zero default modern boleh dipakai.

**FLSM:** Semua subnet hasil pecahan ukuran mask sama besar. Cocok kebutuhan host tiap subnet relatif sama. Kebalikan VLSM variabel menyesuaikan kebutuhan.

Rumus: bit pinjam=ceil(log2 kebutuhan subnet), prefix baru=lama+pinjam, block size=256-oktet terakhir mask baru atau kelipatan oktet yang berubah.

### 2. Perhitungan

#### Soal 1: 192.168.1.0/24 -> 4 subnet

Butuh 4=>2 bit (2^2=4). /24+2=/26 mask 255.255.255.192 host bits 6 =>62 host per subnet block 64.

| Subnet | Network | First | Last | Broadcast |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 192.168.1.0/26 | 192.168.1.1 | 192.168.1.62 | 192.168.1.63 |
| 2 | 192.168.1.64/26 | 192.168.1.65 | 192.168.1.126 | 192.168.1.127 |
| 3 | 192.168.1.128/26 | 192.168.1.129 | 192.168.1.190 | 192.168.1.191 |
| 4 | 192.168.1.192/26 | 192.168.1.193 | 192.168.1.254 | 192.168.1.255 |

Analisa /26 ideal lab kecil 62 host usable karena subnet-zero boleh.

#### Soal 2: 132.10.0.0/16 -> 10 subnet

Butuh 10=>ceil(log2 10)=4 bit (16 subnet tersedia). /20 mask 255.255.240.0 host bits 12=>4094 host block oktet 3 =16.

| # | Network | Range | Broadcast |
| :--- | :--- | :--- | :--- |
| 1 | 132.10.0.0/20 | 132.10.0.1-15.254 | 132.10.15.255 |
| 2 | 132.10.16.0/20 | 132.10.16.1-31.254 | 132.10.31.255 |
| 3 | 132.10.32.0/20 | 132.10.32.1-47.254 | 132.10.47.255 |
| 4 | 132.10.48.0/20 | 132.10.48.1-63.254 | 132.10.63.255 |
| 5 | 132.10.64.0/20 | 132.10.64.1-79.254 | 132.10.79.255 |
| 6 | 132.10.80.0/20 | 132.10.80.1-95.254 | 132.10.95.255 |
| 7 | 132.10.96.0/20 | 132.10.96.1-111.254 | 132.10.111.255 |
| 8 | 132.10.112.0/20 | 132.10.112.1-127.254 | 132.10.127.255 |
| 9 | 132.10.128.0/20 | 132.10.128.1-143.254 | 132.10.143.255 |
| 10 | 132.10.144.0/20 | 132.10.144.1-159.254 | 132.10.159.255 |

Sisa 6 cadangan 160.0/20 s.d. 240.0/20 untuk ekspansi. FLSM /20 masih boros 4094 host jika riil cuma ratusan alasan butuh VLSM.

#### Soal 3: 17.8.0.0/16 -> 4 subnet

Butuh 4=>2 bit=>/18 mask 255.255.192.0 host 14=>16382 host block oktet 3 =64.

| # | Network | Range | Broadcast |
| :--- | :--- | :--- | :--- |
| 1 | 17.8.0.0/18 | 17.8.0.1-63.254 | 17.8.63.255 |
| 2 | 17.8.64.0/18 | 17.8.64.1-127.254 | 17.8.127.255 |
| 3 | 17.8.128.0/18 | 17.8.128.1-191.254 | 17.8.191.255 |
| 4 | 17.8.192.0/18 | 17.8.192.1-255.254 | 17.8.255.255 |

Aslinya kelas A /8 tapi soal base /16. Hasil /18 16382 host masih longgar.

#### Soal 4: 8.32.0.0/12 -> 6 subnet

Base /12 8.32.0.0-8.47.255.255. Butuh 6=>3 bit=>/15 mask 255.254.0.0 host 17=>131070 host block oktet 2 =2.

| # | Network | Range | Broadcast |
| :--- | :--- | :--- | :--- |
| 1 | 8.32.0.0/15 | 8.32.0.1-8.33.255.254 | 8.33.255.255 |
| 2 | 8.34.0.0/15 | 8.34.0.1-8.35.255.254 | 8.35.255.255 |
| 3 | 8.36.0.0/15 | 8.36.0.1-8.37.255.254 | 8.37.255.255 |
| 4 | 8.38.0.0/15 | 8.38.0.1-8.39.255.254 | 8.39.255.255 |
| 5 | 8.40.0.0/15 | 8.40.0.1-8.41.255.254 | 8.41.255.255 |
| 6 | 8.42.0.0/15 | 8.42.0.1-8.43.255.254 | 8.43.255.255 |

Sisa 2 cadangan 8.44.0.0/15 8.46.0.0/15. /15 131k host sangat besar tidak efisien FLSM kecuali ISP regional tunjukkan butuh VLSM.

### 3. Validasi Topologi

Desain valid: tiap subnet punya router interface IP gateway first usable, switch L2 host subnet sama, tidak overlap network broadcast unik, routing static/dynamic agar antar subnet ping, verifikasi ping host subnet 1 ke subnet 2 sukses TTL -1. Contoh Soal 1 router 4 subinterface gateway .1 .65 .129 .193. Host .10 ping .200 lewat router.

---

## C. Kesimpulan

FLSM jumlah bit pinjam ceil(log2 kebutuhan subnet). Kenaikan bit pinjam kurangi host bit eksponensial. /24->/26 62 host ideal lab, /16->/20 dan /18 ribuan host cenderung boros tanpa VLSM. Pemahaman block size dan cek overlap penting agar topologi tanpa konflik alamat.
