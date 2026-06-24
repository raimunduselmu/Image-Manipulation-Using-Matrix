import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# FUNGSI GAMBAR
# ==========================================
def render_spaceship(ax, matriks, warna, judul):

    x = np.append(matriks[0, :], matriks[0, 0])
    y = np.append(matriks[1, :], matriks[1, 0])

    ax.plot(
        x, y,
        marker='o',
        color=warna,
        linewidth=2.5
    )

    ax.fill(x, y, color=warna, alpha=0.3)

    ax.set_title(judul)

    ax.grid(True)

    ax.axhline(0, color='black')
    ax.axvline(0, color='black')

    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)

    ax.set_aspect('equal')


# ==========================================
# INPUT USER
# ==========================================
print("=== INPUT PARAMETER TRANSFORMASI ===")

tx = float(input("Masukkan Translasi X : "))
ty = float(input("Masukkan Translasi Y : "))

sudut = float(input("Masukkan Sudut Rotasi (derajat) : "))

sx = float(input("Masukkan Faktor Skala X : "))
sy = float(input("Masukkan Faktor Skala Y : "))

kx = float(input("Masukkan Faktor Shearing X : "))


# ==========================================
# OBJEK AWAL (HOMOGEN)
# ==========================================
V_awal = np.array([
    [0,  2,  0, -2],
    [4, -2,  0, -2],
    [1,  1,  1,  1]
])

# ==========================================
# TRANSLASI
# ==========================================
T = np.array([
    [1, 0, tx],
    [0, 1, ty],
    [0, 0, 1]
])

V_translasi = T @ V_awal


# ==========================================
# ROTASI
# ==========================================
theta = np.radians(sudut)

R = np.array([
    [np.cos(theta), -np.sin(theta), 0],
    [np.sin(theta),  np.cos(theta), 0],
    [0, 0, 1]
])

V_rotasi = R @ V_awal


# ==========================================
# SKALASI
# ==========================================
S = np.array([
    [sx, 0, 0],
    [0, sy, 0],
    [0, 0, 1]
])

V_skalasi = S @ V_awal


# ==========================================
# REFLEKSI SUMBU Y
# ==========================================
RefY = np.array([
    [-1, 0, 0],
    [ 0, 1, 0],
    [ 0, 0, 1]
])

V_refleksi = RefY @ V_awal


# ==========================================
# SHEARING
# ==========================================
ShX = np.array([
    [1, kx, 0],
    [0, 1, 0],
    [0, 0, 1]
])

V_shearing = ShX @ V_awal


# ==========================================
# VISUALISASI
# ==========================================
fig, axs = plt.subplots(2, 3, figsize=(15, 9))

fig.suptitle(
    "SIMULASI TRANSFORMASI GEOMETRI 2D",
    fontsize=15,
    fontweight='bold'
)

render_spaceship(
    axs[0,0],
    V_awal,
    'blue',
    'Objek Awal'
)

render_spaceship(
    axs[0,1],
    V_translasi,
    'green',
    f'Translasi ({tx},{ty})'
)

render_spaceship(
    axs[0,2],
    V_rotasi,
    'red',
    f'Rotasi {sudut}°'
)

render_spaceship(
    axs[1,0],
    V_skalasi,
    'purple',
    f'Skalasi ({sx},{sy})'
)

render_spaceship(
    axs[1,1],
    V_refleksi,
    'orange',
    'Refleksi Sumbu Y'
)

render_spaceship(
    axs[1,2],
    V_shearing,
    'cyan',
    f'Shearing {kx}'
)

plt.tight_layout()
plt.show()


# ==========================================
# OUTPUT NUMERIK
# ==========================================
print("\n=== MATRIKS TRANSLASI ===")
print(T)

print("\n=== MATRIKS ROTASI ===")
print(np.round(R,2))

print("\n=== MATRIKS SKALASI ===")
print(S)

print("\n=== MATRIKS REFLEKSI ===")
print(RefY)

print("\n=== MATRIKS SHEARING ===")
print(ShX)