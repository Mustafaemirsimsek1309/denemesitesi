import streamlit as st
import random

# Sayfa Ayarları
st.set_page_config(page_title="Zeki Bilgisayara Karşı XOX", page_icon="🧠", layout="centered")

# --- TELEFONDA YAN YANA DURMAYA ZORLAYAN CSS KODU ---
st.markdown(
    """
    <style>
    /* Sütunların (columns) mobilde alt alta gelmesini kesin olarak engeller */
    [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        width: 100% !important;
    }
    [data-testid="column"] {
        width: 33.33% !important;
        flex: 1 1 auto !important;
    }
    /* Butonların içindeki yazıların şık durması için */
    .stButton button {
        font-size: 24px !important;
        font-weight: bold !important;
        height: 60px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- BAŞLIK ---
st.title("Streamlit Proje Portalı 💻")
st.write("Sadece Python kullanılarak sıfırdan geliştirildi. Aşağıdaki arayüzü ve oyunu test edebilirsin.")

st.divider()

# --- ANKET ---
st.markdown("### 📋 Prototip Değerlendirmesi")
durum = st.radio(
    "Sence genel sistem tasarımı nasıl olmuş?",
    options=["Gelişmiş ve Başarılı 👍", "Yetersiz 👎", "Biraz daha çalışılmalı 🛠️"],
    horizontal=True
)

st.divider()

# --- AKILLI OYUN ALANI ---
st.markdown("### 🎯 Sana Özel Bir Oyun Yaptım: Zeki Bilgisayara Karşı XOX!")
st.write("Mobil uyumlu 3x3 kare alan. Bilgisayarı yenmeye çalış!")

# Hafızayı kuralım
if "tahta" not in st.session_state:
    st.session_state.tahta = [" " for _ in range(9)]
    st.session_state.kazanan = None

# Kazananı kontrol eden yollar
YOLLAR = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], # Yataylar
    [0, 3, 6], [1, 4, 7], [2, 5, 8], # Dikeyler
    [0, 4, 8], [2, 4, 6]             # Çaprazlar
]

def kazananı_kontrol_et():
    for yol in YOLLAR:
        if st.session_state.tahta[yol[0]] == st.session_state.tahta[yol[1]] == st.session_state.tahta[yol[2]] != " ":
            return st.session_state.tahta[yol[0]]
    if " " not in st.session_state.tahta:
        return "Berabere"
    return None

# --- ZEKİ BİLGİSAYAR MOTORU ---
def bilgisayar_hamle_yapsin():
    tahta = st.session_state.tahta
    
    # 1. Adım: Kendisi kazanabiliyor mu? (Saldırı)
    for yol in YOLLAR:
        durum = [tahta[yol[0]], tahta[yol[1]], tahta[yol[2]]]
        if durum.count("O") == 2 and durum.count(" ") == 1:
            boş_indeks = yol[durum.index(" ")]
            tahta[boş_indeks] = "O"
            return

    # 2. Adım: Oyuncu kazanmak üzere mi? (Savunma)
    for yol in YOLLAR:
        durum = [tahta[yol[0]], tahta[yol[1]], tahta[yol[2]]]
        if durum.count("X") == 2 and durum.count(" ") == 1:
            boş_indeks = yol[durum.index(" ")]
            tahta[boş_indeks] = "O"
            return

    # 3. Adım: Merkez (Orta) kutu boş mu?
    if tahta[4] == " ":
        tahta[4] = "O"
        return

    # 4. Adım: Mecburen rastgele oyna
    bos_yerler = [i for i, kutu in enumerate(tahta) if kutu == " "]
    if bos_yerler:
        secim = random.choice(bos_yerler)
        tahta[secim] = "O"

# Durumu kontrol et
st.session_state.kazanan = kazananı_kontrol_et()

# Durum Mesajları
if st.session_state.kazanan:
    if st.session_state.kazanan == "Berabere":
        st.info("🤝 Berabere bitti!")
    elif st.session_state.kazanan == "X":
        st.success("👑 Bilgisayarı yendin! Tebrikler!")
        st.balloons()
    elif st.session_state.kazanan == "O":
        st.error("🤖 Bilgisayar kazandı!")

# --- GARANTİLİ MATRİS ÇİZİMİ ---
for i in range(0, 9, 3):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        icerik1 = st.session_state.tahta[i]
        if icerik1 == " " and not st.session_state.kazanan:
            if st.button(" ", key=f"btn_{i}", use_container_width=True):
                st.session_state.tahta[i] = "X"
                st.session_state.kazanan = kazananı_kontrol_et()
                if not st.session_state.kazanan:
                    bilgisayar_hamle_yapsin()
                st.rerun()
        else:
            st.button(icerik1, key=f"dis_{i}", disabled=True, use_container_width=True)

    with col2:
        icerik2 = st.session_state.tahta[i+1]
        if icerik2 == " " and not st.session_state.kazanan:
            if st.button(" ", key=f"btn_{i+1}", use_container_width=True):
                st.session_state.tahta[i+1] = "X"
                st.session_state.kazanan = kazananı_kontrol_et()
                if not st.session_state.kazanan:
                    bilgisayar_hamle_yapsin()
                st.rerun()
        else:
            st.button(icerik2, key=f"dis_{i+1}", disabled=True, use_container_width=True)

    with col3:
        icerik3 = st.session_state.tahta[i+2]
        if icerik3 == " " and not st.session_state.kazanan:
            if st.button(" ", key=f"btn_{i+2}", use_container_width=True):
                st.session_state.tahta[i+2] = "X"
                st.session_state.kazanan = kazananı_kontrol_et()
                if not st.session_state.kazanan:
                    bilgisayar_hamle_yapsin()
                st.rerun()
        else:
            st.button(icerik3, key=f"dis_{i+2}", disabled=True, use_container_width=True)

st.write("") 

# Yeniden Başlatma
if st.button("Oyunu Yeniden Başlat 🔄"):
    st.session_state.tahta = [" " for _ in range(9)]
    st.session_state.kazanan = None
    st.rerun()

st.divider()
st.caption("Geliştirici: Terminal Modu v7 | Mayıs 2026")