import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Konfigurasi Halaman
st.set_page_config(page_title="Fuzzy Tingkat Kemacetan", page_icon="🚗", layout="centered")

# --- FUNGSI KEANGGOTAAN FUZZY ---
def mu_lancar(x):
    if x <= 0:
        return 1.0
    elif 0 < x < 500:
        return (500 - x) / 500.0
    else:
        return 0.0

def mu_padat(x):
    if x <= 0 or x >= 1000:
        return 0.0
    elif 0 < x <= 500:
        return x / 500.0
    elif 500 < x < 1000:
        return (1000 - x) / 500.0

def mu_macet(x):
    if x <= 500:
        return 0.0
    elif 500 < x < 1000:
        return (x - 500) / 500.0
    else:
        return 1.0

# --- SIDEBAR INPUT ---
st.sidebar.title("Pengaturan Input")
# Slider untuk input jumlah kendaraan
x_val = st.sidebar.slider("Jumlah Kendaraan", min_value=0, max_value=1000, value=300, step=1)

# --- PROSES PERHITUNGAN ---
val_lancar = mu_lancar(x_val)
val_padat = mu_padat(x_val)
val_macet = mu_macet(x_val)

# Menentukan kategori dominan
kategori_dict = {
    "Lancar": val_lancar,
    "Padat": val_padat,
    "Macet": val_macet
}
kategori_dominan = max(kategori_dict, key=kategori_dict.get)
nilai_dominan = kategori_dict[kategori_dominan]

# --- UI STREAMLIT ---

# 1. Interpretasi
st.header("Interpretasi")
st.success(f"Jumlah kendaraan {x_val} lebih dominan pada kategori **{kategori_dominan}** dengan derajat keanggotaan {nilai_dominan:.4f}")

# 2. Tabel Derajat Keanggotaan
st.header("Tabel Derajat Keanggotaan 🔗")
df_keanggotaan = pd.DataFrame({
    "Kategori": ["Lancar", "Padat", "Macet"],
    "Derajat Keanggotaan": [f"{val_lancar:.4f}", f"{val_padat:.4f}", f"{val_macet:.4f}"]
})
# Menghilangkan index default saat ditampilkan
st.table(df_keanggotaan.set_index("Kategori"))

# 3. Grafik Fungsi Keanggotaan
st.header("Grafik Fungsi Keanggotaan")

# Membuat data untuk plotting grafik Matplotlib
x_plot = np.linspace(0, 1000, 1000)
y_lancar = [mu_lancar(i) for i in x_plot]
y_padat = [mu_padat(i) for i in x_plot]
y_macet = [mu_macet(i) for i in x_plot]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x_plot, y_lancar, label="Lancar (Linear Turun)", color="#1f77b4", linewidth=2)
ax.plot(x_plot, y_padat, label="Padat (Segitiga)", color="#ff7f0e", linewidth=2)
ax.plot(x_plot, y_macet, label="Macet (Linear Naik)", color="#2ca02c", linewidth=2)

# Garis putus-putus untuk nilai input saat ini
ax.axvline(x=x_val, color='teal', linestyle='--', label=f'Input = {x_val}')

ax.set_title("Grafik Himpunan Fuzzy Tingkat Kemacetan", fontsize=10)
ax.set_xlabel("Jumlah Kendaraan", fontsize=9)
ax.set_ylabel("Derajat Keanggotaan $\mu(x)$", fontsize=9)
ax.set_xlim(0, 1000)
ax.set_ylim(0, 1.1)
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(fontsize=8, loc='best')

# Tampilkan plot ke Streamlit
st.pyplot(fig)

# 4. Contoh Perhitungan
st.header("Contoh Perhitungan")
st.markdown(f"**Input Jumlah Kendaraan = {x_val}**")

# Menampilkan rumus menggunakan LaTeX
st.latex(rf"\mu_{{lancar}}({x_val}) = {val_lancar:.2f}")
st.latex(rf"\mu_{{padat}}({x_val}) = {val_padat:.2f}")
st.latex(rf"\mu_{{macet}}({x_val}) = {val_macet:.2f}")

# 5. Kesimpulan
st.header("Kesimpulan")
st.info(f"""
Pada jumlah kendaraan {x_val} diperoleh:
* Lancar = {val_lancar:.2f}
* Padat = {val_padat:.2f}
* Macet = {val_macet:.2f}

Kategori dominan adalah **{kategori_dominan}**.
""")
