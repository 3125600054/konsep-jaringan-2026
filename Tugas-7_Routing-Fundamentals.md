# Tugas 7 - Routing Fundamentals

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

Rujukan kursus resmi APNIC Academy Routing Fundamentals:
- Modul 1: Routing Basics (RIB, FIB, Longest Prefix Match)
- Modul 2: Use Cases of Static Routes (Default, Blackhole, Floating, ECMP)
- Modul 3: OSPF Basics (Link-State IGP, SPF Dijkstra, OSPFv2 & OSPFv3)
- Modul 4: IS-IS Basics (OSI Layer 2/CLNS IGP, NET Address, Two-Level Hierarchy)
- Modul 5: BGP Basics (Path-Vector EGP, IBGP vs EBGP, Path Attributes, Best Path Selection)
Buat essay komprehensif + presentasi konsep.

---

## B. Jawaban

### Modul 1: Routing Basics - RIB, FIB, Longest Prefix Match

Routing adalah proses pemilihan jalur untuk meneruskan paket dari source ke destination berdasarkan tabel routing.

**RIB (Routing Information Base):** Tabel kontrol tempat semua informasi rute dari berbagai sumber (direct connected, static, OSPF, BGP) dikumpulkan. RIB bisa punya banyak rute ke tujuan sama dengan metric berbeda.

**FIB (Forwarding Information Base):** Tabel data plane yang dipakai forwarding hardware ASIC/TCAM. FIB isinya rute terbaik yang dipilih dari RIB setelah best path selection. FIB dioptimasi untuk lookup cepat Longest Prefix Match.

**Longest Prefix Match:** Router pilih rute dengan prefix paling panjang paling spesifik yang cocok dengan destination IP. Contoh ada 0.0.0.0/0 dan 10.252.108.0/25 dan paket tujuan 10.252.108.10, yang dipakai /25 bukan /0 karena lebih panjang.

Proses lookup: destination IP AND dengan netmask tiap entry, cocok simpan, pilih yang mask terpanjang.

### Modul 2: Use Cases of Static Routes

Static route dikonfigurasi manual administrator, cocok untuk topologi kecil atau edge.

**1. Default Route:** 0.0.0.0/0 atau ::/0. Mengarahkan semua trafik yang tidak match rute lain ke upstream. Dipakai di stub network atau exit ke Internet.

```
ip route 0.0.0.0 0.0.0.0 10.252.108.1
```

**2. Blackhole Route:** Rute ke Null0 untuk buang paket yang tidak diinginkan dan cegah routing loop. Penting saat summary route: kalau summary /20 diadvertise tapi child subnet belum lengkap, paket ke child yang tidak ada bisa loop via default. Blackhole drop lokal.

```
ip route 10.252.108.0 255.255.254.0 Null0
```

**3. Floating Static:** Static dengan AD lebih tinggi dari dynamic protocol. Jadi backup saat dynamic down.

```
ip route 0.0.0.0 0.0.0.0 10.252.108.1 10   <- primary
ip route 0.0.0.0 0.0.0.0 10.252.108.2 100  <- floating backup AD 100
```

Saat link primary putus, floating aktif.

**4. ECMP (Equal Cost Multi-Path):** Dua static route cost sama ke tujuan sama via next-hop berbeda. Router lakukan load balancing.

```
ip route 10.10.0.0 255.255.0.0 192.168.1.1
ip route 10.10.0.0 255.255.0.0 192.168.2.1
```

ECMP hashing per flow agar tidak out-of-order, bukan per packet.

### Modul 3: OSPF Basics

OSPF Open Shortest Path First Link-State IGP.

**Konsep:**
- Setiap router bangun Link-State Database LSDB dengan LSA dari semua router di area sama.
- Jalankan algoritma Dijkstra SPF untuk hitung shortest path tree ke semua destinasi.
- Konvergensi cepat jika topologi berubah, lebih scalable dari RIP yang distance vector.

**OSPFv2 vs OSPFv3:**
- v2 untuk IPv4 RFC 2328.
- v3 untuk IPv6 RFC 5340, juga bisa IPv4, pakai link-local untuk adjacency.

**Area:** Hirarki 2 level, Area 0 backbone wajib. Inter-area via ABR, external via ASBR. Manfaat kecilkan LSDB dan SPF domain, batasi flooding.

**Metric:** Cost = reference bandwidth / interface bandwidth. Lower cost lebih baik. Bisa tune.

**Neighbors:** Hello 10 detik, dead 40 detik, state Down->Init->2Way->ExStart->Exchange->Loading->Full.

**LSA Tipe:** Router LSA, Network LSA, Summary LSA, ASBR Summary, External LSA.

OSPF cocok untuk enterprise dan ISP IGP karena fast convergence, loop free, support ECMP dan VLSM.

### Modul 4: IS-IS Basics

IS-IS Intermediate System to Intermediate System juga Link-State IGP, dulu untuk OSI CLNS.

**Perbedaan OSPF vs IS-IS:**
- IS-IS berjalan langsung di atas Layer 2 bukan IP, pakai CLNP, lebih netral.
- Addressing pakai NET Network Entity Title format OSI: Area ID + System ID + NSEL. Contoh 49.0001.1921.6800.1001.00
- Two-level hierarchy Level 1 intra-area, Level 2 inter-area backbone, mirip OSPF Area 0 tapi lebih fleksibel.
- PDU: IIH Hello, LSP Link State PDU, PSNP CSNP untuk sync.

**Keunggulan IS-IS di ISP besar:** Mudah extend untuk IPv6 dan MPLS, TLV flexible, flooding lebih efisien, konvergensi cepat dan stabil untuk jaringan core besar. Banyak Tier1 ISP pakai IS-IS sebagai IGP utama di atasnya BGP.

### Modul 5: BGP Basics

BGP Border Gateway Protocol Path-Vector EGP untuk antar Autonomous System AS.

**IBGP vs EBGP:**
- EBGP peering antar AS berbeda, ubah next-hop, tambah AS_PATH.
- IBGP peering dalam AS sama, tidak ubah next-hop default, perlu full mesh atau route reflector karena split horizon IBGP tidak forward route IBGP ke IBGP lain.

**Path Attributes:**
- Well-known mandatory: AS_PATH, NEXT_HOP, ORIGIN
- Well-known discretionary: LOCAL_PREF (IBGP, higher better keluar AS), ATOMIC_AGGREGATE
- Optional transitive: COMMUNITY, AGGREGATOR
- Optional non-transitive: MED (Multi-Exit Discriminator, lower better masuk AS, EBGP comparison), ORIGINATOR_ID, CLUSTER_LIST

**Best Path Selection Cisco urutan:**
1. Highest Weight (Cisco proprietary lokal router)
2. Highest LOCAL_PREF
3. Locally originated via network/redistribute
4. Shortest AS_PATH
5. Lowest ORIGIN type IGP<EGP<INCOMPLETE
6. Lowest MED
7. EBGP over IBGP
8. Lowest IGP metric to next-hop
9. Oldest EBGP etc
10. Lowest router ID

**Use case BGP:** Interconnect ISP, multi-homing, Internet global 100k+ prefixes. BGP carry ratusan ribu rute dengan filtering via community dan prefix-list. Tidak cepat konvergen seperti IGP tapi scalable.

### Rangkuman Routing Fundamentals

| Aspek | Static | OSPF/IS-IS IGP | BGP EGP |
| :--- | :--- | :--- | :--- |
| Scope | Lokal/manual | Dalam AS | Antar AS |
| Convergence | Tidak ada | Cepat detik | Lambat menit |
| Scalability | Kecil | Sedang ribuan rute | Besar ratusan ribu |
| Algorithm | Manual | Link-State Dijkstra | Path-Vector policy |
| Use case | Default, blackhole, stub, backup | Enterprise/ISP core | ISP Internet |

Implementasi praktis kampus: default static di edge ke ISP, OSPF atau IS-IS sebagai IGP internal untuk loopback dan infrastruktur, BGP untuk peering jika multi-homing atau konek ke IX.

### Presentasi Konsep

Jika diperlukan slide presentasi, poin utama per slide:
1. Slide 1: Judul Routing Fundamentals.
2. Slide 2: RIB vs FIB vs Longest Prefix Match diagram.
3. Slide 3-6: Static route use cases default blackhole floating ECMP dengan contoh config.
4. Slide 7-9: OSPF LSDB Dijkstra Area LSA tipe.
5. Slide 10-11: IS-IS NET Two-Level vs OSPF Area.
6. Slide 12-14: BGP IBGP vs EBGP Attributes Best Path.
7. Slide 15: Kesimpulan pilih routing sesuai skala.

---

## C. Kesimpulan

Routing Fundamentals dari APNIC membedakan RIB sebagai control plane tempat kumpul semua sumber rute dan FIB sebagai data plane forwarding via Longest Prefix Match. Static route punya peran penting untuk default route ke Internet, blackhole untuk cegah loop summary, floating untuk backup, dan ECMP untuk load balance. OSPF dan IS-IS sebagai Link-State IGP menyediakan konvergensi cepat dengan SPF Dijkstra, OSPF dengan hirarki Area 0 dan IS-IS dengan Level 1/Level 2 dan addressing NET OSI. BGP sebagai Path-Vector EGP menghubungkan antar AS dengan attribute LOCAL_PREF, AS_PATH, MED, COMMUNITY dan best path selection bertahap. Kombinasi ketiga jenis routing ini membentuk arsitektur kampus dan ISP yang robust dan scalable.
