# Tugas 5 - Traceroute dan TTL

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

Analisis mendalam cara kerja traceroute/tracert, siklus hidup TTL dan Hop Limit IPv6, respon ICMP Time Exceeded Type 11 Code 0 dan Unreachable, arsitektur router Fast Path hardware ASIC/TCAM vs Slow Path CPU, verifikasi RFC 1071 IP Header Checksum dan visualisasi latensi.

---

## B. Jawaban

### 1. Mekanisme Traceroute

Traceroute bekerja dengan memanfaatkan field Time To Live TTL di header IP.

Langkah:
1. Pengirim kirim paket probe pertama dengan TTL=1.
2. Router pertama terima, TTL decremente jadi 0, karena 0 packet dibuang dan router kirim balik ICMP Time Exceeded Type 11 Code 0 ke pengirim dengan IP router sebagai source. Pengirim catat hop 1.
3. Ulangi dengan TTL=2, router pertama decremente jadi 1 forward, router kedua jadi 0 dan balas Time Exceeded. Hop 2 tercatat.
4. Lanjut TTL=3,4,... sampai paket sampai tujuan. Tujuan balas ICMP Echo Reply atau Port Unreachable tergantung implementasi.

Perbedaan implementasi:
- Windows `tracert` pakai ICMP Echo Request.
- Unix/Linux `traceroute` default pakai UDP port 33434-33534 yang tidak ada service, tujuan balas ICMP Port Unreachable Type 3 Code 3.
- Keduanya valid, hasilnya mirip, tapi firewall bisa blok salah satu sehingga hasil beda.

### 2. Siklus Hidup TTL dan IPv6 Hop Limit

TTL 8 bit 0-255. Dihabiskan tiap hop router decremente 1. Jika sebelum forward TTL=1, setelah decremente jadi 0 paket dibuang dan ICMP Time Exceeded dikirim. Tujuannya cegah routing loop tak hingga.

IPv6 tidak pakai TTL tapi Hop Limit mekanisme sama. Initial nilai umum 64, 128, 255 tergantung OS. Linux 64, Windows 128.

Produk sampingan TTL dipakai traceroute untuk mapping path.

### 3. ICMP Time Exceeded dan Unreachable

ICMP Type 11 Code 0 Time Exceeded: TTL habis di transit, router kembalikan header IP asli + 8 byte pertama payload agar pengirim tahu paket mana.

ICMP Type 3 Destination Unreachable berisi code:
- 0 Net unreachable
- 1 Host unreachable
- 3 Port unreachable (dipakai traceroute UDP saat sampai tujuan)
- 4 Fragmentation needed
- dll

Untuk traceroute, pengirim bedakan Time Exceeded sebagai hop intermediate dan Port Unreachable/Echo Reply sebagai tanda sampai tujuan.

### 4. Anomali Probe * * *

Output traceroute kadang tampil `* * *` di satu hop. Penyebab:
- Router diset tidak balas ICMP Time Exceeded karena alasan keamanan atau rate limiting CPU.
- Firewall intermediate blok ICMP kembali ke pengirim.
- Router slow path overload tidak sempat proses TTL 0 karena sibuk forwarding fast path.

Bukan berarti path putus, hanya hop tersebut silent. Jika hop setelahnya masih balas, packet tetap lewat hop yang silent tersebut via fast path.

### 5. Arsitektur Router Fast Path vs Slow Path

Fast Path Data Plane:
- Forwarding dilakukan di hardware ASIC, TCAM, Network Processor.
- Cek FIB Longest Prefix Match sangat cepat 0.5 ms ilustrasi.
- Paket TTL>1 langsung forward tanpa ganggu CPU.

Slow Path Control Plane:
- Paket yang perlu perhatian khusus naik ke CPU: TTL=0, IP options, paket untuk router sendiri, ICMP perlu generate, routing protocol.
- Lebih lambat 15 ms ilustrasi, tergantung beban CPU.
- Jika CPU sibuk, ICMP Time Exceeded bisa ter-delay atau ter-drop memicu * * *.

Diagram ada di `assets/tugas-5/fast_vs_slow_path_architecture.png`:

![Fast vs Slow Path](./assets/tugas-5/fast_vs_slow_path_architecture.png)

Implikasi: traceroute adalah pengukuran slow path, bukan fast path. Latensi Time Exceeded lebih besar dari latensi forwarding real data. Jadi latensi traceroute bukan latensi aplikasi yang sesungguhnya.

### 6. RFC 1071 IP Header Checksum

Checksum IP header 16 bit dihitung dengan ones complement sum.

Algoritma:
1. Set checksum field jadi 0.
2. Jumlahkan semua word 16 bit.
3. Jika carry keluar 16 bit, tambah kembali ke LSB.
4. Hasil akhir ones complement.

Program `Traceroute_TTL_Analyzer.py` di `assets/tugas-5/` mengimplementasikan ini.

Output run:
```
Header: 4500003c1c46400040060000ac100a63ac100a0c
Checksum: 0xb1e6
Verifikasi: 0x0000 VALID
```

Verifikasi valid jika penjumlahan ulang termasuk checksum hasilnya 0xFFFF complement jadi 0.

Checksum ini recalc tiap hop karena TTL berubah.

### 7. Visualisasi Latensi Traceroute

Program simulasi latensi realistis: hop awal 2-5 ms, naik bertahap 12,15,22,28,35,40,55,62 ms plus jitter +-1.5 ms. Grafik ada di `assets/tugas-5/traceroute_latency_analysis.png`:

![Latency Analysis](./assets/tugas-5/traceroute_latency_analysis.png)

Analisa:
- Latensi naik seiring jarak hop dan  hop transatlantik biasanya spike.
- Jitter kecil menandakan antrian masih stabil.
- Jika satu hop naik drastis lalu hop berikutnya turun kembali, kemungkinan ICMP rate limit bukan forward delay.
- Jika latensi naik terus menerus tidak turun, indikasi congestion path atau rute memutar tidak geografis.

### 8. Praktik Aman Menggunakan Traceroute

- Jangan traceroute flood ke tujuan produksi karena memicu alarm firewall dan beban CPU slow path.
- Pakai 1-3 probe per TTL cukup, tidak perlu 10.
- Jika ingin akurat path forward, kombinasi TCP traceroute port 80/443 lebih lolos firewall daripada UDP/ICMP.
- Untuk IPv6 pakai Hop Limit dan ICMPv6 Type 3 Code 0 Time Exceeded.

---

## C. Kesimpulan

Traceroute memanfaatkan decremente TTL dan ICMP Time Exceeded Type 11 Code 0 untuk memetakan hop demi hop. Windows tracert pakai ICMP Echo, Unix pakai UDP port 33434 yang hasil akhirnya Port Unreachable. Anomali * * * disebabkan router silent tidak balas ICMP karena rate limit atau security. Arsitektur router bedakan fast path hardware cepat untuk forward TTL>1 dan slow path CPU lambat untuk generate ICMP saat TTL=0. Checksum RFC 1071 harus direcalc tiap hop karena TTL berubah. Visualisasi latensi menunjukkan traceroute mengukur slow path, sehingga interpretasi harus hati-hati tidak disamakan dengan latency data plane aplikasi.
