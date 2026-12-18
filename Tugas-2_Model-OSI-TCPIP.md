# Tugas 2 - Model OSI dan TCP/IP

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

Model referensi OSI 7 lapisan dan TCP/IP 4/5 lapisan, 30 soal Level A ingatan, B penerapan, C evaluasi: layanan/antarmuka/protokol, PDU segment/datagram/packet/frame, enkapsulasi DNS dan HTTP/3 QUIC, perubahan header di router, NAT, diagnosis DNS dan HTTPS, VXLAN+IPsec, enkripsi per layer, retry storm.

---

## B. Jawaban

### Level A

1. Komunikasi berlapis: modularitas pecah kompleksitas, interoperabilitas vendor beda tetap bisa konek, fleksibilitas ubah satu layer tidak rusak lain.
2. Layanan fungsi dari layer bawah untuk layer atas. Antarmuka SAP titik akses minta layanan. Protokol aturan format antar entitas setara di layer sama perangkat berbeda.
3. 7 OSI bawah-atas: Physical bit mentah, Data Link frame MAC error, Network IP routing, Transport end-to-end flow control segmentasi, Session buka/kelola/tutup sesi, Presentation enkripsi kompresi translasi, Application antarmuka user.
4. 4 TCP/IP: Application, Transport, Internet, Network Access.
5. 5 lapis pisah Network Access jadi Physical+Data Link agar analisis hardware MAC lebih mudah.
6. TCP Segment PDU Transport connection-oriented reliable. UDP Datagram connectionless. IP Packet PDU Network bungkus segment/datagram IP src/dst. Frame PDU Data Link bungkus packet MAC src/dst + FCS.
7. Header kontrol di depan, payload data asli dari layer atas, trailer kontrol di belakang untuk error check FCS/CRC.
8. Enkapsulasi pembungkusan atas-bawah saat kirim. Dekapsulasi pelepas bawahan-atas saat terima.
9. Multiplexing gabung trafik banyak aplikasi ke satu jalur pakai port. Demultiplexing pisah ke aplikasi tepat berdasar port tujuan.
10. OSI kerangka teori bukan stack software nyata seperti TCP/IP.

### Level B

1. Pemetaan: Application HTTP DNS, Transport TCP UDP TLS di atas TCP, QUIC di atas UDP tapi fungsi transport, Internet IPv4 IPv6 ICMP, Network Access Ethernet Wi-Fi.
2. DNS: Ethernet Header | IPv4 Header | UDP Header | DNS Data | Ethernet Trailer. Pengenal: MAC EtherType 0x0800, IP Protocol 17 UDP, UDP port 53, DNS Transaction ID.
3. HTTP/3: Ethernet | IP | UDP | QUIC Header | HTTP/3 Data | Ethernet Trailer. Pengenal MAC, IP, port 443, Connection ID QUIC. QUIC pakai UDP hanya pembungkus, reliabilitas ordering multiplexing enkripsi ditangani QUIC sendiri.
4. Lewat router tanpa NAT berubah MAC src/dst tiap hop, TTL -1 checksum IP recalc. Tetap IP src/dst, port, payload.
5. NAT ubah IP src/dst ke publik router, port TCP/UDP ikut ubah, checksum recalc.
6. TCP checksum salah di Wireshark karena offload Tx di NIC, capture sebelum hardware isi, di wire sebenarnya benar.
7. IP bisa nama gagal: Application DNS mati typo domain, Transport port 53 blok firewall, Internet rute ke DNS putus, OS hosts salah mapping.
8. Ping OK HTTPS gagal: port 443 blok, service tidak listen, TLS cert expired cipher mismatch, Path MTU drop paket besar TLS, SYN backlog penuh, SNI mismatch.
9. Koneksi TCP terikat IP+port ganti IP putus. Sesi aplikasi jaga status via token/cookie/Connection ID QUIC. Contoh pindah Wi-Fi ke 4G streaming login tetap karena session token atau QUIC migrasi.
10. Enkripsi tidak selalu Presentation karena defense in depth: MACsec L2 amanin kabel fisik, IPsec L3 amanin tunnel antar site, TLS L4 amanin aplikasi spesifik.

### Level C

1. "OSI tidak relevan" keliru. Tetap bahasa industri L2 switch L3 router L7 firewall, nilai pedagogis tinggi.
2. Strict layering isolasi masalah perubahan satu layer aman, kerugian overhead tidak aware fisik. Cross-layer bantu nirkabel info RSSI ke TCP adaptasi tapi rusak modularitas jika aplikasi bergantung hardware spesifik.
3. Wi-Fi sibuk: L1 RSSI/SNR buruk interferensi, L2 high retrans delay CSMA/CA padat, L3 jitter bufferbloat AP, L4 loss UDP/RTP video patah.
4. Lab tangkap tanpa sensitif: curl api.github.com incognito filter hanya IP tujuan, terlihat Ethernet IP TCP handshake TLS handshake HTTP/2 frame tanpa cookie/kredensial.
5. VXLAN atas IPsec: Outer Eth | Outer IP IPsec | ESP | Inner IP | UDP | VXLAN | Inner Eth | Inner IP | TCP/UDP | Data. Risiko MTU double encaps +>100 byte overhead, MTU 1500 fragmentasi berat, solusi jumbo 9000.
6. MACsec L2 terminasi port switch scope link lokal. IPsec L3 terminasi router/gateway scope antar network. TLS L4/L7 terminasi proses aplikasi scope data aplikasi. App E2EE L7 terminasi device end user server perantara tidak baca.
7. NGFW proxy load balancer langgar strict layering baca payload L7 untuk inspeksi, putus koneksi, bagi beban. Necessary violation.
8. Integritas berkas end-to-end principle cek di Application pakai hash SHA-256. Cek di router/transport tidak jamin file tidak rusak di disk atau aplikasi. Fungsi semantik harus di ujung.
9. Retry storm: latency tinggi client L7 proxy mesh L7 TCP L4 retransmit barengan request bengkak eksponensial cascading failure. Solusi exponential backoff jitter circuit breaker.
10. Model terbaik pemula 5 lapis Physical Data Link Network Transport Application. Presisi sesuai realitas internet, pisah L1/L2 beda kabel vs MAC jelas, hilangkan kerumitan Session/Presentation yang di software modern menyatu di Application. Keterbatasan enkripsi/kompresi jelaskan sebagai bagian Application.

---

## C. Kesimpulan

OSI 7 lapis referensi teori jaga bahasa standar, TCP/IP 4/5 lapis implementasi nyata. PDU segment datagram packet frame, enkapsulasi dekapsulasi, perubahan header di router, NAT, checksum offload, QUIC Connection ID, VXLAN-IPsec, retry storm menunjukkan pentingnya berpikir layer ketat tapi fleksibel saat troubleshooting.
