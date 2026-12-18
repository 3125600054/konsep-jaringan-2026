# Tugas 3 - Harmonisa dan IP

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

Physical layer: fungsi, analog vs digital, amplitudo frekuensi fase panjang gelombang, bandwidth Hz vs bit rate, bit rate vs symbol rate, redaman distorsi noise interferensi, dB vs dBm, Manchester self-clocking, block coding vs scrambling vs enkripsi, media kabel fiber. Level B perhitungan 8-state, Nyquist, Shannon, daya dB, link budget radio/optik, 4096-QAM, lebar kanal vs AP, split pair, fiber flapping. Level C evaluasi 600m, link budget, Nyquist-Shannon-QAM-FEC-Adaptive, survei Wi-Fi 100 user, WDM vs tarik kabel, PoE, redundansi, klaim throughput vendor, IMT-2030, praktikum SNR-modulasi-throughput. Plus visualisasi harmonisa Fourier dan IP classful.

---

## B. Jawaban

### Level A

1. Physical mentransmisikan bit mentah jadi sinyal fisik. Data Link ubah frame jadi bit serahkan ke Physical. Saat terima sebaliknya.
2. Data analog kontinu seperti suara. Data digital diskrit 0/1. Sinyal analog gelombang kontinu amplitudo/frekuensi tanpa batas. Sinyal digital pulsa diskrit High/Low.
3. Amplitudo tinggi puncak. Frekuensi siklus per detik Hz. Fase sudut acuan relatif awal siklus. Panjang gelombang jarak fisik satu siklus penuh.
4. Bandwidth Hz rentang frekuensi lewat media f max - f min. Laju bit bps jumlah bit data asli per detik.
5. Bit rate bit per detik. Symbol rate perubahan sinyal per detik. Satu simbol bisa bawa >1 bit.
6. Redaman pelemahan kekuatan makin jauh. Distorsi perubahan bentuk akibat respon frekuensi tidak rata. Noise acak luar campur sinyal asli. Interferensi gangguan pemancar lain frekuensi sama.
7. dB relatif rasio penguatan/pelemahan. dBm absolut acuan 1 mW 0 dBm =1 mW.
8. Manchester selalu transisi di tengah periode bit H-L atau L-H sebagai clock agar sinkron tanpa jalur clock terpisah.
9. Block coding tambah redundancy deteksi/koreksi error 4B/5B. Scrambling acak urutan bit cegah deret 0/1 panjang jaga sinkron. Enkripsi ubah payload pakai kunci agar tidak dibaca.
10. Twisted pair tembaga pilin murah 100m rentan EMI. Coax shield lebih baik TV kabel. MMF inti besar LED jarak <2 km murah. SMF inti kecil laser >10 km tahan dispersi.

### Level B

1. 8 keadaan: log2 8=3 bit per simbol. 10 Mbaud*3=30 Mbps.
2. Nyquist: 2*B*log2(L)=2*5000*log2 8=30000 bps=30 kbps.
3. SNR 30 dB linear 10^(30/10)=1000. Shannon C=B*log2(1+SNR)=3000*log2 1001≈29897 bps.
4. 100W->25W: 10*log10(0.25)=-6.02 dB turun.
5. Link radio: 20 dBm+6 dBi-92 dB+3 dBi=-63 dBm.
6. Link optik: total loss serat 3+4*0.5+2*0.2=5.4 dB. Terima -1-5.4=-6.4 dBm.
7. 4096-QAM butuh SNR sangat tinggi titik rapat sedikit noise salah baca fallback modulasi lebih rendah.
8. Lebar kanal 20->80 MHz naikin speed per user tapi kurangi kanal bebas interferensi tidak cocok padat. Tambah AP bagi user ke sel kecil 20/40 MHz kurangi kontensi naikin kapasitas total.
9. Split pair salah pasang pilin kontinuitas DC tetap lolos continuity tester tapi crosstalk induktif tinggi rusak sinyal AC Ethernet.
10. Fiber flapping hipotesis konektor kotor debu atau bending berlebih. Uji cek tekukan, VFL lampu merah cek bocor, cleaner pen, OPM/OTDR.

### Level C

600m: UTP tidak layak max 100m. Radio P2P biaya sedang fleksibel rawan cuaca interferensi. SMF terbaik puluhan km bandwidth tinggi tahan petir stabil.

Link budget: Gain Tx power Tx antenna Rx antenna, Loss cable FSPL obstacle rain, Margin fade margin cadangan cuaca.

Nyquist batas teoritis bebas noise berdasar level sinyal, Shannon batas absolut nyata akibat SNR. QAM modulasi tinggi mendekati Shannon, FEC koreksi error, adaptive turun otomatis kalau SNR buruk.

Survei Wi-Fi 100: min 2 AP bagi beban, passive survey RSSI min -65 dBm tidak tumpang tindih co-channel, kanal 20 MHz 5/6 GHz, active stress 100 device ukur latency loss throughput.

WDM vs tarik kabel: WDM tingkatkan kapasitas puluhan kali satu helai hemat galian, tapi fiber putus semua lambda putus. Tarik baru mahal konstruksi tapi diversifikasi failure.

PoE high power: bundle panas butuh Cat6A gauge tebal, switch butuh PSU budget besar UPS besar, risiko sparking cabut RJ45 aktif.

Redundansi backbone: dua rute fisik berbeda diverse routing satu udara satu tanah pipa pelindung, catu daya dua sumber PLN genset redundant PSU, perangkat dua switch/router independen VRRP/LACP.

Klaim throughput=PHY rate salah. PHY mentah kepotong overhead preamble header MAC PHY, kontrol ACK RTS/CTS, tunggu CSMA/CA interframe backoff, retransmit interferensi.

IMT-2030 2026 masih proses standardisasi konsolidasi visi riset spektrum ITU-R 3GPP, fokus metodologi bukan produk jadi.

Praktikum SNR-modulasi-throughput: 2 AP router laptop iPerf. Dekat 1m catat SNR MCS throughput, pindah jauh ukur penurunan MCS throughput, korelasikan jarak vs SNR vs MCS vs throughput.

### Visualisasi Harmonisa Fourier

Gelombang kotak:
```
f(t)=4/pi * [ sin(t)/1 + sin(3t)/3 + sin(5t)/5 + ... ]
```

Sinyal kotak ideal butuh harmonisa tak hingga artinya bandwidth tak hingga tidak mungkin di media nyata. UTP terbatas 100 MHz hanya sejumlah harmonisa lewat, makanya Ethernet pakai encoding efisien Manchester 4B/5B PAM5 agar tidak butuh bandwidth besar.

Program ada di `./assets/tugas-3/fourier_synthesis.py`. Hasil:

![Perbandingan Harmonisa - n=1,3,5,9](./assets/tugas-3/fourier_n_comparison.png)

![Spektrum Amplitudo](./assets/tugas-3/fourier_spectrum.png)

Analisa program mensintesis dari ganjil saja karena gelombang kotak simetri ganjil. Pada n=1 masih sinus murni jauh dari kotak. n=3 dan 5 mulai curam dengan overshoot Gibbs. n=9 sudah mendekati kotak tapi ripple di puncak masih ada. Spektrum turun 1/n energi dominan di harmonisa rendah, harmonisa tinggi kecil tapi penting untuk ketajaman tepi. Analogi jaringan media bandwidth rendah potong harmonisa tinggi bikin sinyal digital membulat sulit beda 0/1 menyebabkan bit error, butuh equalizer dan modulasi adaptif.

### Pengalamatan IP Classful

| IP | Kelas | Network | Host | Mask |
| :--- | :--- | :--- | :--- | :--- |
| 10.252.108.10 | A | 10.0.0.0 | 0.0.108.10 | /8 |
| 192.168.1.20 | C | 192.168.1.0 | .20 | /24 |
| 172.16.5.4 | B | 172.16.0.0 | .5.4 | /16 |
| 8.8.8.8 | A | 8.0.0.0 | .8.8 | /8 |
| 132.10.5.7 | B | 132.10.0.0 | .0.5.7 | /16 |

Classful usang sekarang CIDR, tapi konsep kelas bantu paham pembagian awal dan alasan butuh subnetting.

---

## C. Kesimpulan

Physical layer mentransmisikan sinyal dengan batasan bandwidth redaman noise interferensi yang batasi bit rate maksimal menurut Nyquist dan Shannon. Manchester self-clocking block coding media UTP vs fiber jelaskan pemilihan media. Visualisasi Fourier bukti kotak ideal butuh bandwidth tak hingga sehingga media nyata butuh encoding efisien agar data tetap andal.
