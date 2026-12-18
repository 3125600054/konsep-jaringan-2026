# Tugas 1 - Pengantar Jaringan

> **Nama:** Muhammad Elvathar Ramadhanovic  
> **NRP:** 3125600054  
> **Kelas:** 2 D4 Teknik Informatika B  
> **Prodi:** S.Tr. Teknik Informatika  
> **Mata Kuliah:** Konsep Jaringan  
> **Dosen:** Dr. Ferry Astika Saputra, ST, M.Sc.  
> **Institusi:** Politeknik Elektronika Negeri Surabaya  
> **Tahun:** 2026

---

## A. Soal - Level Pendahuluan

1. Jelaskan kabel UTP Cat 1 sampai Cat 9.
2. Jelaskan standar Wi-Fi 802.11 a/b/g/n/ac/ax/be.
3. Buat timeline sejarah internet.
4. Interpretasikan hasil pengukuran Fast.com.
5. Jawab latihan Bab 1 - Pengantar Jaringan Internet (26 soal Level A, B, C).

---

## B. Jawaban

### 1. Kabel UTP Cat 1 - Cat 9

| Kategori | Bandwidth | Kecepatan Max | Jarak | Penggunaan |
| :--- | :--- | :--- | :--- | :--- |
| Cat 1 | <1 MHz | 1 Mbps | - | Telepon analog POTS |
| Cat 2 | 4 MHz | 4 Mbps | 100m | Token Ring era 80-an |
| Cat 3 | 16 MHz | 10 Mbps | 100m | 10BASE-T, PABX |
| Cat 4 | 20 MHz | 16 Mbps | 100m | Token Ring 16 Mbps |
| Cat 5 | 100 MHz | 100 Mbps | 100m | Fast Ethernet, deprecated |
| Cat 5e | 100 MHz | 1 Gbps | 100m | Gigabit dasar, crosstalk lebih baik |
| Cat 6 | 250 MHz | 1 Gbps (10G hingga 55m) | 100m | Ada spline anti-interferensi |
| Cat 6a | 500 MHz | 10 Gbps | 100m | 10 Gbps full 100m |
| Cat 7 | 600 MHz | 10 Gbps | 100m | Wajib shielded S/FTP, ISO |
| Cat 7a | 1000 MHz | 10 Gbps+ | 100m | Augmented untuk multimedia |
| Cat 8 | 2000 MHz | 25/40 Gbps | 30m | Datacenter switch-to-server |
| Cat 9 | - | - | - | Bukan standar resmi, industri mentok Cat 8 |

UTP murni hanya sampai Cat 6. Cat 7 ke atas wajib STP/SFTP.

### 2. Standar Wi-Fi IEEE 802.11

| Generasi | Standar | Frekuensi | Speed | Ciri |
| :--- | :--- | :--- | :--- | :--- |
| Legacy | 802.11 | 2.4 GHz | 2 Mbps | Pertama 1997 |
| Wi-Fi 1 | 802.11b | 2.4 GHz | 11 Mbps | Adopsi massal |
| Wi-Fi 2 | 802.11a | 5 GHz | 54 Mbps | Pertama 5 GHz |
| Wi-Fi 3 | 802.11g | 2.4 GHz | 54 Mbps | 54 Mbps di 2.4 GHz |
| Wi-Fi 4 | 802.11n | 2.4 & 5 GHz | 600 Mbps | MIMO, dual-band |
| Wi-Fi 5 | 802.11ac | 5 GHz | 6.9 Gbps | Channel 80/160 MHz |
| Wi-Fi 6/6E | 802.11ax | 2.4/5/6 GHz | 9.6 Gbps | OFDMA |
| Wi-Fi 7 | 802.11be | 2.4/5/6 GHz | 46 Gbps | MLO |
| Wi-Fi 8 | 802.11bn | 2.4/5/6 GHz | ~100 Gbps | Ultra High Reliability |

### 3. Timeline Sejarah Internet

| Tahun | Peristiwa | Dampak |
| :--- | :--- | :--- |
| 1969 | ARPANET | Packet switching, pesan "LO" |
| 1971 | Email Ray Tomlinson | Populerkan @ |
| 1983 | TCP/IP Flag Day | Lahir arsitektur global |
| 1989-1991 | WWW Tim Berners-Lee | HTML, HTTP, URL, browser |
| 1995 | Komersialisasi dot-com | Amazon, eBay |
| 1998 | Google | Search modern |
| 2004 | Web 2.0 Facebook | User-generated content |
| 2007 | iPhone | Mobile internet |
| 2010-sekarang | Cloud, IoT, 5G, AI | Infrastruktur terdistribusi |

### 4. Fast.com

Contoh: Download 10 Mbps, Upload 27 Mbps, Unloaded 28 ms, Loaded 224 ms, Client Sukolilo, Server SG/JP, 50MB/120MB volume.

Analisa: Download 10 Mbps cukup 1080p single device. Upload 27 Mbps bagus untuk Zoom HD. Unloaded 28 ms responsif <50 ms. Loaded 224 ms indikasi bufferbloat antrean router numpuk. Lokasi IP Sukolilo, server CDN SG/JP. Volume untuk sampling stabilitas.

### 5. Latihan Bab 1

**Level A**

1. Jaringan komputer sistem interkoneksi perangkat otonom untuk tukar data dan sharing. Unsur: node, media transmisi, protokol, layanan/data.
2. Perangkat otonom punya CPU memori OS sendiri, proses mandiri bukan terminal bisu.
3. Data informasi biner bermakna. Sinyal representasi fisik listrik/cahaya/radio agar merambat. Paket potongan data + header alamat.
4. PAN personal 1 user. LAN di bawah 1 otoritas privat cepat. MAN konek beberapa LAN sekota via provider. WAN lintas yurisdiksi butuh operator publik routing kompleks.
5. Intranet privat internal. Ekstranet intranet dibuka terbatas untuk vendor/mitra. Internet publik global terbuka.
6. Wi-Fi teknologi akses lokal IEEE 802.11 layer fisik/data link. Internet interkoneksi global. Bisa konek Wi-Fi tanpa internet untuk sharing lokal.
7. Client peminta, server penyedia selalu listen, peer setara jadi client+server.
8. Bandwidth kapasitas teori max. Throughput kecepatan aktual termasuk overhead/retransmit. Goodput payload bersih aplikasi.
9. Nodal delay: processing cek header/cari rute, queuing antre di buffer, transmission L/R, propagation d/s jarak bagi kecepatan rambat.
10. Internet infrastruktur fisik + IP/TCP. Web salah satu layanan di atasnya pakai HTTP/HTTPS. Lain: SMTP/IMAP, SSH, DNS.

**Level B**

11. 1000 byte =8000 bit via 10 Mbps. d_trans=8000/10e6=0.8 ms. Belum termasuk d_proc, d_queue, d_prop.
12. Throughput rendah satu lantai: interferensi Wi-Fi overcrowded, kabel uplink fallback 1G->100M, QoS rate limit, switch/AP overload broadcast/malware, duplex mismatch collision.
13. Backup file delay-tolerant loss-intolerant metrik throughput dan 0% loss. Video call real-time loss-tolerant metrik latency dan jitter rendah.
14. Dua ISP tiang ducting sama: redundansi buruk Single Point of Failure. Galian bikin dua putus barengan. Harus path diversity independen.
15. Tambah bandwidth tidak kurangi akses server jauh: dominan propagation delay batas kecepatan cahaya fiber ~200.000 km/s. Bandwidth hanya kurangi d_trans. TCP butuh RTT handshake.
16. 99.9% downtime=0.001*8760 jam=8.76 jam=8 jam 45 menit. 99.99%=0.0001*525600=52.56 menit. Naik satu 9 potong downtime 10x.
17. Client-server kontrol terpusat kelebihan, kelemahan bottleneck single point failure saat ribuan user. P2P skalabilitas agregat naik saat user tambah, kelemahan koordinasi kompleks risiko malware.
18. Fisik star ke rack, logis bus karena hub broadcast. VLAN fisik star ke switch sama, logis terpisah subnet tanpa L3 tidak saling lihat.

**Level C**

19. Klasifikasi kampus: Mahasiswa bandwidth besar internet umum block manajemen. Staf admin akses SIAKAD intranet filter ketat. Tamu captive portal client isolation block IP privat. Kamera isolasi tanpa internet hanya ke NVR upload stabil. Lab riset bandwidth tinggi latency rendah di balik firewall sendiri. Alasan segmentasi kecilkan broadcast domain, hemat resource, cegah lateral malware.
20. "Internal tidak perlu enkripsi karena firewall" salah. Confidentiality attacker lolos 1 host bisa sniff password plain. Integrity tanpa TLS bisa MITM ubah respons. Availability bisa inject reset palsu bikin lumpuh. Zero trust.
21. Internet tanpa otoritas pusat: IETF bikin RFC konsensus, ICANN koordinasi nama/nomor, ribuan AS konek BGP. Manfaat permissionless innovation tahan failure. Risiko adopsi lambat IPv6 puluhan tahun, rentan BGP hijack/route leak.
22. Circuit dedicated boros saat hening tapi jaminan latency konstan. Packet berbagi statistik efisien tapi rentan jitter loss. Suara modern bisa di packet karena QoS DSCP prioritas, jitter buffer, codec Opus PLC, transport UDP/RTP ringan.
23. Diagnosis internet lambat: wawancara waktu/cakupan/media, speedtest throughput/latency/jitter, ping bertahap gateway/DNS/1.1.1.1, traceroute. Hipotesis pindah kabel cek AP, ganti DNS cek resolver, cek dashboard router uplink 100%. Sukses 0% loss gateway, RTT <20 ms lokal, portal load <2 detik.
24. IPv6 Indonesia Google ukur % akses Google via IPv6. APNIC ukur capable+preferred via script iklan. Indonesia ~26-27% 2026. Beda metodologi Google sampel ekosistem Google peering, APNIC random global, Happy Eyeballs pengaruhi preferensi.
25. LEO satelit kampus terpencil: latency 25-50 ms vs GEO 600 ms, throughput 100-220 Mbps cukup kuliah online. Biaya terminal/langganan murah vs tarik fiber ratusan km. Hujan lebat rain fade Ku/Ka. Pengelolaan plug-and-play tapi butuh router QoS. Keamanan wajib VPN IPsec/WireGuard karena nirkabel terbuka.
26. Otomatisasi: konsistensi naik hilangkan typo ribuan baris. Dampak kesalahan membesar template salah nyebar massal detik outage luas. Kontrol teknis validasi digital twin Batfish/GNS3, canary 5% dulu, commit-confirm rollback. Kontrol proses GitOps version control, peer review four-eyes 2 senior.

---

## C. Kesimpulan

Fondasi jaringan mencakup media UTP Cat 1-9, standar Wi-Fi sampai Wi-Fi 8, sejarah ARPANET hingga cloud, metrik fast.com, delay, bandwidth vs throughput vs goodput, klasifikasi kampus, dan evaluasi arsitektur client-server vs P2P. Pemahaman zero trust dan troubleshooting berbasis bukti jadi dasar untuk OSI, subnetting, dan routing.
