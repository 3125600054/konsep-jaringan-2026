"""
Visualisasi Harmonisa Fourier - Gelombang Kotak
Tugas 3 Konsep Jaringan
Muhammad Elvathar Ramadhanovic - 3125600054
"""
import numpy as np
import matplotlib.pyplot as plt

T = 2 * np.pi
t = np.linspace(0, T, 1000)

def square_wave_fourier(t, n_harmonics=9):
    result = np.zeros_like(t)
    for n in range(1, n_harmonics + 1, 2):
        result += (4 / (np.pi * n)) * np.sin(n * t)
    return result

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Sintesis Gelombang Kotak via Deret Fourier", fontsize=14, fontweight='bold')

configs = [1, 3, 5, 9]
for ax, n_max in zip(axes.flat, configs):
    wave = square_wave_fourier(t, n_max)
    ax.plot(t, wave, label=f"n=1..{n_max}", linewidth=2)
    ax.set_title(f"{n_max} Harmonisa (ganjil)")
    ax.set_xlabel("Waktu (rad)")
    ax.set_ylabel("Amplitudo")
    ax.grid(True, alpha=0.3)
    ax.legend()

plt.tight_layout()
plt.savefig("fourier_n_comparison.png", dpi=150)

fig2, ax2 = plt.subplots(figsize=(8, 4))
n_vals = list(range(1, 20, 2))
amplitudes = [4 / (np.pi * n) for n in n_vals]
ax2.stem(n_vals, amplitudes)
ax2.set_title("Spektrum Amplitudo Harmonisa Gelombang Kotak")
ax2.set_xlabel("Harmonisa n (ganjil)")
ax2.set_ylabel("Amplitudo 4/(pi*n)")
ax2.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("fourier_spectrum.png", dpi=150)
print("[ok] saved 2 images")
