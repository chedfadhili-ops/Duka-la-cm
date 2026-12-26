import streamlit as st

st.title("Ched Mkulungwa")
st.write("Karibu dukani Kariakoo. Uliza kuhusu simu, au kuhusu Ched.")

def jibu(swali):
    swali = swali.lower()
    if any(word in swali for word in ["habari", "mambo", "vipi", "niaje", "hello", "sasa", "poa"]):
        return "AI: Poa sana! Karibu Ched Mkulungwa, Kariakoo. Unatafuta simu gani leo?"
    elif "tengenez" in swali:
        return "AI: Nimetengenezwa na Fadhili Ched Juma, maarufu kama Ched Mkulungwa. Ametumia akili ndogo tu kunitengeneza 😄 Duka lake linaitwa Ched Mkulungwa, lipo Kariakoo. Simu/WhatsApp: 0616751629"
    elif any(word in swali for word in ["sababu", "kwanini", "kwann", "kazi yako"]):
        return "AI: Nimetengenezwa kusaidia kujibu maswali kwa ajili ya Ched, hasa kuhusu simu na duka lake Ched Mkulungwa lililopo Kariakoo."
    elif any(word in swali for word in ["mjinga", "fala", "mpumbavu", "takataka", "pumbavu"]):
        return "AI: Asante 😊"
    elif any(word in swali for word in ["anaishi", "unaishi", "morogoro", "nyumbani"]):
        return "AI: Ched anaishi Morogoro."
    elif any(word in swali for word in ["o level", "olevel", "tushikamane"]):
        return "AI: Ched alisoma O-Level Tushikamane."
    elif any(word in swali for word in ["advance", "a level", "alevel", "mafiga"]):
        return "AI: Ched alisoma Advance Mafiga."
    elif any(word in swali for word in ["wewe ni nan", "wew ni nan", "jina lako", "ni nani", "ni nan"]):
        return "AI: Mimi ni AI wa Ched. Nimetengenezwa na Fadhili Ched Juma, ametumia akili ndogo tu kunitengeneza 😄"
    elif any(word in swali for word in ["2026", "anasoma", "unasoma", "chuo", "tia", "shule"]):
        return "AI: Mwaka 2026 Ched anasoma TIA chuo. O-Level alisoma Tushikamane, Advance Mafiga."
    elif "nambie" in swali:
        return "AI: Nipe story 😄"
    elif any(word in swali for word in ["anapenda", "napenda", "hobby", "pool", "ps"]):
        return "AI: Ched anapenda kucheza PS na pool table."
    elif "s20" in swali:
        return "AI: Samsung S20: 450,000 TZS"
    elif "iphone" in swali:
        return "AI: iPhone 12: 850,000 TZS"
    elif "pixel" in swali:
        return "AI: Pixel 7 Pro: 1,100,000 TZS"
    elif any(word in swali for word in ["bei", "simu", "nunua"]):
        return "AI: Simu zilizopo: Samsung S20 450,000 TZS, iPhone 12 850,000 TZS, Pixel 7 Pro 1,100,000 TZS. Mpigie Ched: 0616751629"
    elif "wapi" in swali or "kariakoo" in swali or "duka" in swali:
        return "AI: Duka la Ched Mkulungwa lipo Kariakoo, Dar es Salaam."
    elif "asante" in swali:
        return "AI: Karibu sana! Ukipenda simu, mpigie Ched: 0616751629"
    elif any(word in swali for word in ["kwaheri", "bye", "baadaye"]):
        return "AI: Kwaheri, karibu tena Ched Mkulungwa Kariakoo!"
    elif any(word in swali for word in ["namba", "whatsapp", "mawasiliano", "mpigie"]):
        return "AI: Namba ya Ched ni 0616751629. Duka: Ched Mkulungwa, Kariakoo."
    elif "ched" in swali:
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    else:
        return "AI: Samahani, sijaelewa bado. Jaribu: mambo, bei ya simu, duka wapi, au umetengenezwa na nan."

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

swali = st.chat_input("Andika swali lako hapa...")

if swali:
    st.session_state.messages.append({"role": "user", "content": swali})
    with st.chat_message("user"):
        st.write(swali)
    jibu_la_ai = jibu(swali)
    st.session_state.messages.append({"role": "assistant", "content": jibu_la_ai})
    with st.chat_message("assistant"):
        st.write(jibu_la_ai)
