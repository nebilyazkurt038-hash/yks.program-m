import streamlit as st

st.set_page_config(page_title="YKS Ders Programım", page_icon="📚")

st.title("📚 Haftalık Ders Çalışma Programı")
st.write("Tamamladığın görevlerin yanındaki kutucuğa dokunarak işaretleyebilirsin:")
st.divider()

program = {
    "Pazartesi": "0'dan matematik ve 5 soru paragraf",
    "Salı": "TYT Türkçe ve 5 soru paragraf",
    "Çarşamba": "AYT Edebiyat ve 5 soru paragraf",
    "Perşembe": "0'dan matematik ve 5 soru paragraf",
    "Cuma": "TYT Türkçe ve 5 soru paragraf",
    "Cumartesi": "AYT Edebiyat ve 5 soru paragraf",
    "Pazar": "1 saat haftalık tekrar ve full dinlenme"
}

tamamlanan = 0

for gun, gorev in program.items():
    st.subheader(gun)
    if st.checkbox(gorev, key=gun):
        tamamlanan += 1
    st.write("")

st.divider()
st.progress(tamamlanan / len(program))
st.write(f"**Haftalık İlerleme:** {tamamlanan} / {len(program)} gün tamamlandı!")

if tamamlanan == len(program):
    st.balloons()
    st.success("Tebrikler usta! Bu haftaki tüm hedeflerini tamamladın!")
