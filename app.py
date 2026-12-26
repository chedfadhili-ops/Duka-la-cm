import streamlit as st

st.title("Duka la Simu Kariakoo")
st.write("Karibu, uliza kuhusu simu zetu")

swali = st.text_input("Andika swali lako hapa").lower()

if swali:
    if "mambo" in swali or "habari" in swali:
        st.write("AI: Poa sana, karibu. Unatafuta simu gani?")
    elif "s20" in swali:
        st.write("AI: Samsung S20 ni 400,000, delivery bure")
    elif "s10" in swali:
        st.write("AI: Samsung S10 ni 380,000, delivery bure")
    elif "pixel" in swali:
        st.write("AI: Google Pixel 3a ni 350,000, delivery bure")
    elif "wapi" in swali:
        st.write("AI: Tuko Kariakoo, karibu sana")
    elif "delivery" in swali:
        st.write("AI: Delivery ni bure kabisa")
    elif "pungufu" in swali or "kubwa" in swali:
        st.write("AI: Naweza kukupunguzia kidogo, bei ya mwisho ni 340,000")
    elif "nakubali" in swali:
        st.write("AI: Safi, nitume jina, namba na mahali ulipo")
    elif any(word in swali for word in ["umetengenezwa na nani", "imetengenezwa na nani", "nani amekutengeneza", "mmiliki", "boss wako"]):
        st.write ("AI: Nimetengenezwa na Fadhili Ched Juma, maarufu kama Ched Mkulungwa. Ametumia akili ndogo tu kunitengeneza 😄 Duka lake linaitwa Chud Mkulungwa, lipo Kariakoo. Simu/WhatsApp: 0616751629")
    elif any(word in swali for word in ["kwa sababu gani", "kwanini umetengenezwa", "kazi yako"]):
        st.write("AI: Nimetengenezwa kusaidia kujibu maswali kwa ajili ya Ched, hasa kuhusu simu na duka lake Chud Mkulungwa lililopo Kariakoo.")
    elif any(word in swali for word in ["mjinga", "fala", "mpumbavu", "takataka", "pumbavu"]):
        st.write("AI: Asante 😊")
    elif any(word in swali for word in ["anaishi", "unaishi", "morogoro"]):
        st.write("AI: Ched anaishi Morogoro.")
    elif any(word in swali for word in ["o level", "olevel", "tushikamane"]):
        st.write("AI: Ched alisoma O-Level Tushikamane.")
    elif any(word in swali for word in ["advance", "a level", "alevel", "mafiga"]):
        st.write("AI: Ched alisoma Advance Mafiga.")
    elif any(word in swali for word in ["wewe ni nani", "wew ni nan", "jina lako"]):
        st.write("AI: Mimi ni AI wa Ched. Nimetengenezwa na Fadhili Ched Juma, ametumia akili ndogo tu kunitengeneza 😄")
    elif any(word in swali for word in ["2026", "anasoma", "chuo", "tia"]):
        st.write("AI: Mwaka 2026 Ched anasoma TIA chuo.")
    elif "nambie" in swali:
        st.write("AI: Nipe story 😄")
    elif any(word in swali for word in ["anapenda", "napenda nini", "hobby", "pool", "ps"]):
        st.write("AI: Ched anapenda kucheza PS na pool table.")
    elif any(word in swali for word in ["uko poa", "mzima", "unaendeleaje", "niaje"]):
        st.write("AI: Niko poa kabisa, asante. Wewe je, nikusaidie nini kuhusu simu?")
    elif "asante" in swali:
        st.write("AI: Karibu sana! Ukipenda simu, mpigie Ched: 0616751629")
    elif any(word in swali for word in ["kwaheri", "bye", "baadaye"]):
        st.write("AI: Kwaheri, karibu tena Chud Mkulungwa Kariakoo!")
    elif any(word in swali for word in ["namba ya ched", "whatsapp", "mawasiliano", "0616751629"]):
        st.write("AI: Namba ya Ched ni 0616751629. Duka: Chud Mkulungwa, Kariakoo.")
    elif "ched" in swali:
        st.write("AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table.")
    else:
        st.write("AI: Samahani, sijaelewa. Uliza kuhusu S20, S10 au Pixel")
