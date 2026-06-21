import streamlit as st
from datetime import datetime, timedelta, time

# ==========================================
# CONFIGURASI HALAMAN WEB
# ==========================================
st.set_page_config(page_title="Kalkulator ETA Navigasi", page_icon="🚢", layout="centered")

st.title("🚢 Kalkulator ETA & Navigasi Pelayaran")
st.write("Masukkan data pelayaran di bawah ini untuk menghitung perkiraan waktu tiba (ETA).")
st.markdown("---")

# ==========================================
# INPUT DATA VIA UI WEB
# ==========================================
kolom1, kolom2 = st.columns(2)

with kolom1:
    # 1. Input Tanggal Berangkat
    tgl_berangkat = st.date_input("Tanggal Keberangkatan", datetime.now().date())
    
    # 2. Input Jam & Menit (Dipecah agar kelipatan 6 dan mudah diganti)
    st.write("**Jam Keberangkatan (LMT)**")
    sub_jam, sub_menit = st.columns(2)
    
    with sub_jam:
        jam_pilihan = st.number_input("Jam (0-23)", min_value=0, max_value=23, value=13, step=1)
        
    with sub_menit:
        # Membuat list kelipatan 6 otomatis: [0, 6, 12, 18, 24, 30, 36, 42, 48, 54]
        list_menit = list(range(0, 60, 6))
        # format_func digunakan agar angka 6 muncul sebagai "06" di layar browser
        menit_pilihan = st.selectbox("Menit (Kelipatan 6)", options=list_menit, format_func=lambda x: f"{x:02d}", index=1)
    
    # 3. Input Jarak
    jarak = st.number_input("Jarak Pelayaran (NM)", min_value=0.0, value=3000.0, step=10.0)

with kolom2:
    # Input Kecepatan
    kecepatan = st.number_input("Kecepatan Kapal (Knots)", min_value=0.1, value=15.0, step=0.5)
    
    # Input Zona Waktu
    zona_dep = st.number_input("Zona Waktu Keberangkatan (UTC)", min_value=-12, max_value=14, value=7)
    zona_arr = st.number_input("Zona Waktu Kedatangan (UTC)", min_value=-12, max_value=14, value=9)

st.markdown("---")

# ==========================================
# TOMBOL PROSES & LOGIKA KALKULASI
# ==========================================
if st.button("Hitung Estimasi Kedatangan (ETA)", type="primary"):
    
    # Menggabungkan input tanggal, jam, dan menit menjadi satu objek datetime resmi
    waktu_kombinasi = time(hour=jam_pilihan, minute=menit_pilihan)
    waktu_berangkat_gabung = datetime.combine(tgl_berangkat, waktu_kombinasi)
    
    # Logika Kalkulasi
    durasi_jam = jarak / kecepatan
    selisih_zona = zona_arr - zona_dep
    waktu_tiba = waktu_berangkat_gabung + timedelta(hours=durasi_jam) + timedelta(hours=selisih_zona)
    
    # Menampilkan Hasil di Web
    st.subheader("📊 Hasil Analisis Rute Pelayaran")
    
    st.write(f"• **Waktu Keberangkatan:** {waktu_berangkat_gabung.strftime('%Y-%m-%d %H:%M')} (UTC{zona_dep:+})")
    st.write(f"• **Durasi Perjalanan:** {durasi_jam:.1f} Jam " 
             f"({int(durasi_jam // 24)} Hari {int(durasi_jam % 24)} Jam)")
    
    # Menampilkan kotak hijau untuk hasil akhir ETA
    st.success(f"### 🗓️ ETA: {waktu_tiba.strftime('%d %B %Y - Waktu: %H:%M')} (UTC{zona_arr:+})")