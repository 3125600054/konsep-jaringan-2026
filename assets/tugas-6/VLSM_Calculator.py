"""
VLSM Calculator
Tugas 6 Konsep Jaringan
Muhammad Elvathar Ramadhanovic - 3125600054
Alokasi 10.252.108.0/24 untuk Lab A 90 host, Lab B 60 host, Admin 14 host, P2P 2 host
"""
import math
import matplotlib.pyplot as plt
import ipaddress

base = "10.252.108.0/24"
requirements = [
    ("Lab A", 90),
    ("Lab B", 60),
    ("Administrasi", 14),
    ("P2P Link", 2),
]

def needed_prefix(hosts):
    # host + network + broadcast (kecuali /31)
    needed = hosts + 2
    bits = math.ceil(math.log2(needed))
    return 32 - bits, (2**bits - 2)

print(f"Base block: {base}")
print(f"Requirements: {requirements}")

# Sort descending sesuai best practice VLSM terbesar dulu
req_sorted = sorted(requirements, key=lambda x: x[1], reverse=True)

current_ip = ipaddress.IPv4Address("10.252.108.0")
results = []
total_waste = 0
total_needed = sum(h for _, h in requirements)

for name, hosts in req_sorted:
    prefix, usable = needed_prefix(hosts)
    net = ipaddress.IPv4Network(f"{current_ip}/{prefix}", strict=True)
    # Pastikan network align, jika tidak align maju ke network berikutnya yang valid untuk prefix ini
    if ipaddress.IPv4Address(str(current_ip)) != net.network_address:
        # cari network berikutnya yang valid untuk prefix ini
        # maju kelipatan block size
        current_ip = net.network_address
    broadcast = net.broadcast_address
    first = net.network_address + 1
    last = net.broadcast_address - 1
    if prefix == 31:
        first = net.network_address
        last = net.broadcast_address
        usable = 2
    waste = usable - hosts
    total_waste += waste
    results.append({
        "name": name,
        "need": hosts,
        "prefix": prefix,
        "network": str(net.network_address),
        "mask": str(net.netmask),
        "first": str(first),
        "last": str(last),
        "broadcast": str(broadcast),
        "usable": usable,
        "waste": waste,
        "network_obj": net
    })
    print(f"{name:15} need {hosts:3} -> {net.network_address}/{prefix} usable {usable} range {first}-{last} bcast {broadcast} waste {waste}")
    current_ip = net.broadcast_address + 1

total_usable = sum(r["usable"] for r in results)
efficiency = (total_needed / total_usable) * 100 if total_usable else 0
print(f"\nTotal needed {total_needed}, total usable {total_usable}, waste {total_waste}, efisiensi {efficiency:.2f}%")
# Hitung sisa
used_ips = int(current_ip) - int(ipaddress.IPv4Address("10.252.108.0"))
remaining = 256 - used_ips
print(f"Sisa alamat tidak terpakai dari /24: {remaining} alamat")
print(f"IP terpakai sampai {current_ip - 1}, sisa {remaining} alamat dari /24")

# Visualisasi
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# 1. Address block tree (stacked bar)
labels = [f"{r['name']}\n{r['network']}/{r['prefix']}" for r in results]
sizes = [r['network_obj'].num_addresses for r in results]
colors = ['#4CAF50', '#2196F3', '#FFC107', '#9C27B0']
ax1 = axes[0]
ax1.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
ax1.set_title("Partisi Blok Alamat VLSM")

# 2. Host efficiency chart
ax2 = axes[1]
needs = [r['need'] for r in results]
wastes = [r['waste'] for r in results]
x = range(len(results))
ax2.bar(x, needs, label='Needed', color='green', alpha=0.8)
ax2.bar(x, wastes, bottom=needs, label='Waste', color='red', alpha=0.5)
ax2.set_xticks(list(x))
ax2.set_xticklabels([r['name'] for r in results], rotation=15)
ax2.set_ylabel("Jumlah Host")
ax2.set_title(f"Efisiensi Alokasi {efficiency:.1f}%")
ax2.legend()
for i, r in enumerate(results):
    ax2.text(i, r['need']+r['waste']/2, f"{r['usable']}", ha='center', va='center', fontsize=9, fontweight='bold')

# 3. Topologi jaringan kampus (diagram konsep)
ax3 = axes[2]
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 10)
ax3.axis('off')
ax3.set_title("Topologi Jaringan Kampus VLSM", fontweight='bold')
# Core
ax3.add_patch(plt.Rectangle((4, 8), 2, 1, fill=False, edgecolor='black', linewidth=2))
ax3.text(5, 8.5, "Core Router\n10.252.108.0/24", ha='center')
# Cabang
branches = [
    (1, 5, results[0]),  # Lab A
    (4, 5, results[1]),  # Lab B
    (7, 5, results[2]),  # Admin
    (7, 2, results[3]),  # P2P
]
for bx, by, r in branches:
    ax3.plot([5, bx+0.5], [8, by+1], 'k-')
    ax3.add_patch(plt.Rectangle((bx, by), 2, 1, fill=False, edgecolor=colors[branches.index((bx,by,r))], linewidth=2))
    ax3.text(bx+1, by+0.5, f"{r['name']}\n{r['network']}/{r['prefix']}\n{r['need']} host", ha='center', fontsize=8)

plt.tight_layout()
plt.savefig("vlsm_network_topology.png", dpi=150)
print("[ok] Saved vlsm_network_topology.png (gabungan 3 chart)")

# Pisah jadi 3 file individual juga untuk laporan
fig1, ax1_solo = plt.subplots(figsize=(6, 5))
ax1_solo.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
ax1_solo.set_title("Pohon Partisi Blok Alamat VLSM")
plt.tight_layout()
plt.savefig("vlsm_address_block_tree.png", dpi=150)

fig2, ax2_solo = plt.subplots(figsize=(6, 4))
ax2_solo.bar(x, needs, label='Needed', color='green', alpha=0.8)
ax2_solo.bar(x, wastes, bottom=needs, label='Waste', color='red', alpha=0.5)
ax2_solo.set_xticks(list(x))
ax2_solo.set_xticklabels([r['name'] for r in results], rotation=15)
ax2_solo.set_ylabel("Jumlah Host")
ax2_solo.set_title(f"Efisiensi {efficiency:.1f}% - Needed vs Waste")
ax2_solo.legend()
plt.tight_layout()
plt.savefig("vlsm_host_efficiency_chart.png", dpi=150)

print("[ok] Saved 3 VLSM charts")
