"""
Traceroute TTL Analyzer
Tugas 5 Konsep Jaringan
Muhammad Elvathar Ramadhanovic - 3125600054
Analisa mekanisme traceroute, dekrementasi TTL, checksum RFC1071, visualisasi latensi
"""
import matplotlib.pyplot as plt
import random
import struct
import socket

def rfc1071_checksum(header_bytes):
    """Hitung IP header checksum sesuai RFC 1071."""
    if len(header_bytes) % 2 == 1:
        header_bytes += b'\x00'
    s = 0
    for i in range(0, len(header_bytes), 2):
        w = (header_bytes[i] << 8) + header_bytes[i+1]
        s += w
        s = (s & 0xffff) + (s >> 16)
    return ~s & 0xffff

# 1. Simulasi dekrementasi TTL
def simulate_ttl_path(initial_ttl=64, hops=10):
    path = []
    ttl = initial_ttl
    for hop in range(1, hops+1):
        ttl -= 1
        is_expired = ttl == 0
        path.append({"hop": hop, "ttl_remaining": ttl, "expired": is_expired})
        if is_expired:
            break
    return path

print("=== Simulasi TTL Dekrementasi ===")
path = simulate_ttl_path(10, 15)
for p in path:
    print(f"Hop {p['hop']}: TTL sisa {p['ttl_remaining']} {'-> ICMP Time Exceeded' if p['expired'] else ''}")

# 2. Verifikasi checksum
print("\n=== Checksum RFC1071 ===")
# Contoh header IP (20 byte) tanpa checksum
sample_header = bytes([
    0x45, 0x00, 0x00, 0x3c,
    0x1c, 0x46, 0x40, 0x00,
    0x40, 0x06, 0x00, 0x00,  # checksum 0 dulu
    0xac, 0x10, 0x0a, 0x63,
    0xac, 0x10, 0x0a, 0x0c
])
cs = rfc1071_checksum(sample_header)
print(f"Header: {sample_header.hex()}")
print(f"Checksum terhitung: 0x{cs:04x}")

# Masukkan checksum ke header lalu verifikasi (harus 0 jika benar)
header_with_cs = sample_header[:10] + struct.pack('!H', cs) + sample_header[12:]
verify = rfc1071_checksum(header_with_cs)
print(f"Verifikasi (harus 0 jika valid): 0x{verify:04x} {'VALID' if verify==0 else 'INVALID'}")

# 3. Visualisasi latensi traceroute (simulasi data realistis)
print("\n=== Visualisasi Latensi ===")
random.seed(54)
hops_data = list(range(1, 11))
# Latensi naik per hop + jitter random, hop terakhir agak spike
base_lat = [2, 5, 12, 15, 22, 28, 35, 40, 55, 62]
jitter = [random.uniform(-1.5, 1.5) for _ in hops_data]
latencies = [b+j for b, j in zip(base_lat, jitter)]

# Anomali * * * di hop 4 simulasi timeout
latencies_with_loss = latencies.copy()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Plot latensi per hop
ax1.plot(hops_data, latencies, marker='o', linewidth=2, label='RTT ms')
ax1.set_title("Traceroute Latency per Hop (simulasi)")
ax1.set_xlabel("Hop")
ax1.set_ylabel("Latency (ms)")
ax1.grid(True, alpha=0.3)
ax1.legend()
# Tandai anomali
ax1.annotate("* * * anomali probe", xy=(4, latencies[3]), xytext=(4.5, latencies[3]+15),
             arrowprops=dict(arrowstyle='->'), fontsize=9)

# Plot fast path vs slow path konsep
categories = ["Fast Path\n(ASIC/TCAM)", "Slow Path\n(CPU)"]
times = [0.5, 15]  # microseconds vs ms ilustrasi
colors = ["green", "orange"]
ax2.bar(categories, times, color=colors)
ax2.set_title("Fast Path vs Slow Path Router")
ax2.set_ylabel("Waktu proses paket (ilustrasi ms)")
ax2.grid(True, axis='y', alpha=0.3)
for i, v in enumerate(times):
    ax2.text(i, v+0.3, f"{v} ms", ha='center')

plt.tight_layout()
plt.savefig("traceroute_latency_analysis.png", dpi=150)
print("[ok] Saved traceroute_latency_analysis.png")

# Diagram arsitektur fast vs slow path simpel
fig2, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')
ax.set_title("Arsitektur Router: Fast Path vs Slow Path", fontweight='bold')

# Fast path
ax.text(2, 5, "FAST PATH (Data Plane)", ha='center', fontweight='bold', color='green')
ax.add_patch(plt.Rectangle((0.5, 3.5), 3, 1, fill=False, edgecolor='green', linewidth=2))
ax.text(2, 4, "ASIC / TCAM / NP\nForwarding HW", ha='center')
ax.arrow(2, 3.5, 0, -0.8, head_width=0.1, color='green')
ax.text(2, 2.5, "Paket TTL>1\nForward cepat", ha='center')

# Slow path
ax.text(7.5, 5, "SLOW PATH (Control Plane)", ha='center', fontweight='bold', color='orange')
ax.add_patch(plt.Rectangle((6, 3.5), 3, 1, fill=False, edgecolor='orange', linewidth=2))
ax.text(7.5, 4, "CPU Router\nICMP Time Exceeded\nProses TTL=0", ha='center')
ax.arrow(7.5, 3.5, 0, -0.8, head_width=0.1, color='orange')
ax.text(7.5, 2.5, "Paket TTL=0\nNaik ke CPU\nBalas ICMP", ha='center')

ax.annotate("", xy=(3.5, 4), xytext=(6, 4), arrowprops=dict(arrowstyle='->', linestyle='dashed'))

plt.tight_layout()
plt.savefig("fast_vs_slow_path_architecture.png", dpi=150)
print("[ok] Saved fast_vs_slow_path_architecture.png")

print("\n=== Ringkasan ===")
print("Traceroute kerja dengan kirim paket TTL=1,2,3 dst")
print("Tiap router dekrement TTL, kalau 0 balas ICMP Time Exceeded Type 11 Code 0")
print("Fast path forwarding di hardware cepat, slow path paket TTL habis naik ke CPU lemot")
print("Windows tracert pakai ICMP Echo, Unix traceroute pakai UDP default port 33434")
