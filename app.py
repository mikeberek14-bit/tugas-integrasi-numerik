
import streamlit as st

import numpy as np

st.set_page_config(page_title="Aplikasi Integrasi Numerik")

st.title("Aplikasi Integrasi Numerik")
st.write("Menghitung perkiraan nilai integral menggunakan metode numerik.")

# Input fungsi dan batas integral
fungsi = st.text_input("Masukkan fungsi f(x)", "x**2")
a = st.number_input("Batas bawah (a)", value=0.0)
b = st.number_input("Batas atas (b)", value=2.0)
n = st.number_input("Jumlah pias (n)", min_value=1, value=4, step=1)

# Membuat fungsi matematika
def f(x):
    return eval(fungsi, {"x": x, "np": np})

# Memilih metode integrasi
metode = st.selectbox(
    "Pilih metode integrasi",
    ["Trapesium", "Titik Tengah", "Simpson 1/3", "Simpson 3/8"]
)

if st.button("Hitung Integral"):
    h = (b - a) / n

    if metode == "Trapesium":
        x = np.linspace(a, b, n + 1)
        y = f(x)
        hasil = h * (y[0] / 2 + np.sum(y[1:-1]) + y[-1] / 2)

    elif metode == "Titik Tengah":
        x = a + (np.arange(n) + 0.5) * h
        hasil = h * np.sum(f(x))

    elif metode == "Simpson 1/3":
        if n % 2 != 0:
            st.error("Metode Simpson 1/3 membutuhkan n genap.")
            st.stop()

        x = np.linspace(a, b, n + 1)
        y = f(x)
        hasil = h / 3 * (
            y[0] + y[-1]
            + 4 * np.sum(y[1:-1:2])
            + 2 * np.sum(y[2:-1:2])
        )

    elif metode == "Simpson 3/8":
        if n % 3 != 0:
            st.error("Metode Simpson 3/8 membutuhkan n kelipatan 3.")
            st.stop()

        x = np.linspace(a, b, n + 1)
        y = f(x)
        jumlah = 0

        for i in range(1, n):
            if i % 3 == 0:
                jumlah += 2 * y[i]
            else:
                jumlah += 3 * y[i]

        hasil = 3 * h / 8 * (y[0] + jumlah + y[-1])

    st.success(f"Hasil perkiraan integral: {hasil:.6f}")
