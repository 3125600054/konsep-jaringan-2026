# Tugas 6 - VLSM Design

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

Perancangan Variable Length Subnet Mask VLSM dari blok 10.252.108.0/24:
1. Lab A butuh 90 host
2. Lab B butuh 60 host
3. Administrasi butuh 14 host
4. Link P2P butuh 2 host
Hitung alokasi, efisiensi, pencegahan overlapping, engine kalkulator dan diagram topologi.

---

## B. Jawaban

### 1. Prinsip VLSM

VLSM alokasi alamat hemat dengan membagi blok besar menjadi subnet ukuran berbeda sesuai kebutuhan. Best practice urutkan kebutuhan terbesar ke terkecil dulu agar tidak terfragmentasi dan tidak overlap.

Rumus:
- Host bits = ceil(log2(need+2))
- Prefix = 32 - host bits
- Usable = 2^host bits -2 (kecuali /31 usable 2 khusus P2P modern)
- Waste = usable - need
- Efisiensi = total need / total usable *100%

### 2. Perhitungan Manual 10.252.108.0/24

Urutan descending: Lab A 90, Lab B 60, Admin 14, P2P 2.

**Lab A 90 host:**
Need 90+2=92 => 2^7=128 cukup => host bits 7 => /25 usable 126 mask 255.255.255.128.
Network 10.252.108.0/25 range 10.252.108.1-126 broadcast .127 waste 36.

**Lab B 60 host:**
Need 62 => 2^6=64 cukup => /26 usable 62 mask 255.255.255.192.
Network mulai setelah .127 => 10.252.108.128/26 range .129-.190 broadcast .191 waste 2.

**Administrasi 14 host:**
Need 16 => 2^4=16 => /28 usable 14 mask 255.255.255.240.
Network 10.252.108.192/28 range .193-.206 broadcast .207 waste 0 pas.

**P2P 2 host:**
Need 4 => 2^2=4 => /30 usable 2 mask 255.255.255.252.
Network 10.252.108.208/30 range .209-.210 broadcast .211 waste 0 pas.

Total need 90+60+14+2=166 host. Total usable 126+62+14+2=204. Waste 38. Efisiensi 166/204=81.37%. Jika pakai FLSM /25 semua waste jauh lebih besar 338 host terbuang. VLSM hemat signifikan.

Sisa alamat dari /24: IP terpakai sampai 10.252.108.211 sehingga sisa 44 alamat dari .212-.255 masih bisa dipakai untuk ekspansi 10.252.108.212/30, .216/29, .224/28, dll. Tidak ada overlapping karena tiap network align ke block size nya.

### 3. Validasi Tidak Overlapping

Cek biner:
- /25 0-127
- /26 128-191 (mulai 128 kelipatan 64)
- /28 192-207 (mulai 192 kelipatan 16)
- /30 208-211 (mulai 208 kelipatan 4)
Semua unik. Presentasi biner prefix panjang tidak bisa saling tumpang tindih karena pembagian hierarkis.

### 4. Program VLSM Calculator

Ada di `assets/tugas-6/VLSM_Calculator.py`. Program ini urutkan kebutuhan descending, hitung prefix needed, align network, hitung range dan waste, serta generate 3 visualisasi.

Output run:
```
Lab A           need  90 -> 10.252.108.0/25 usable 126 range 10.252.108.1-10.252.108.126 bcast 10.252.108.127 waste 36
Lab B           need  60 -> 10.252.108.128/26 usable 62 range 10.252.108.129-10.252.108.190 bcast 10.252.108.191 waste 2
Administrasi    need  14 -> 10.252.108.192/28 usable 14 range 10.252.108.193-10.252.108.206 bcast 10.252.108.207 waste 0
P2P Link        need   2 -> 10.252.108.208/30 usable 2 range 10.252.108.209-10.252.108.210 bcast 10.252.108.211 waste 0
Total needed 166, total usable 204, waste 38, efisiensi 81.37%
Sisa 44 alamat dari /24
```

Visualisasi:

**Pohon Partisi Blok Alamat:**

![Block Tree](./assets/tugas-6/vlsm_address_block_tree.png)

Analisa: /25 makan 50% dari /24, /26 makan 25%, /28 dan /30 masing-masing 6.25% dan 1.56%. Partisi proporsional dengan kebutuhan.

**Efisiensi Host:**

![Efficiency](./assets/tugas-6/vlsm_host_efficiency_chart.png)

Analisa: Waste terbesar ada di Lab A 36 host karena /25 usable 126 sedangkan need 90. Idealnya bisa pakai 2 subnet /26 tapi nanti ribet routing. Waste Lab B hanya 2 host sangat efisien. Admin dan P2P 0 waste pas.

**Topologi Jaringan:**

![Topologi](./assets/tugas-6/vlsm_network_topology.png)

Analisa: Core router 10.252.108.0/24 sebagai summary, cabang Lab A /25, Lab B /26, Admin /28, P2P /30. P2P biasanya dipakai untuk link antar router. Sisa 44 alamat bisa untuk management VLAN, printer, CCTV.

### 5. Cara Mencegah Overlapping Saat Praktik

- Selalu sort descending terbesar dulu.
- Hitung block size dan pastikan network address kelipatan block size.
- Catat broadcast+1 sebagai start berikutnya.
- Validasi dengan `ipaddress` module Python overlap detection atau hitung biner manual.

---

## C. Kesimpulan

VLSM dari 10.252.108.0/24 untuk 90, 60, 14, 2 host menghasilkan alokasi /25, /26, /28, /30 dengan efisiensi 81.37% dan waste 38 host jauh lebih hemat dari FLSM. Urutan descending dan alignment block size mencegah overlapping. Sisa 44 alamat masih tersedia untuk ekspansi. Implementasi program kalkulator memudahkan validasi dan visualisasi partisi alamat serta topologi kampus.
