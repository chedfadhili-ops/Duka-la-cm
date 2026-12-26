import streamlit as st

st.title("Ched Mkulungwa")
st.write("Karibu dukani Kariakoo. Uliza kuhusu simu, au kuhusu Ched.")

def jibu(swali):
    swali = swali.lower()
    if "habari" in swali:
        return "AI: Habari nzuri! Karibu Ched Mkulungwa, Kariakoo."
    elif "s20" in swali:
        return "AI: Samsung S20: 450,000 TZS"
    elif "iphone" in swali:
        return "AI: iPhone 12: 850,000 TZS"
    elif "wapi" in swali:
        return "AI: Duka lipo Kariakoo, Dar es Salaam."
    elif "pixel" in swali:
        return "AI: Pixel 7 Pro: 1,100,000 TZS"
    elif any(word in swali for word in ["umetengenezwa na nani", "imetengenezwa na nani", "nani amekutengeneza", "mmiliki", "boss wako"]):
        return "AI: Nimetengenezwa na Fadhili Ched Juma, maarufu kama Ched Mkulungwa. Ametumia akili ndogo tu kunitengeneza 😄 Duka lake linaitwa Ched Mkulungwa, lipo Kariakoo. Simu/WhatsApp: 0616751629"
    elif any(word in swali for word in ["kwa sababu gani", "kwanini umetengenezwa", "kazi yako"]):
        return "AI: Nimetengenezwa kusaidia kujibu maswali kwa ajili ya Ched, hasa kuhusu simu na duka lake Ched Mkulungwa lililopo Kariakoo."
    elif any(word in swali for word in ["mjinga", "fala", "mpumbavu", "takataka", "pumbavu"]):
        return "AI: Asante 😊"
    elif any(word in swali for word in ["anaishi", "unaishi", "morogoro"]):
        return "AI: Ched anaishi Morogoro."
    elif any(word in swali for word in ["o level", "olevel", "tushikamane"]):
        return "AI: Ched alisoma O-Level Tushikamane."
    elif any(word in swali for word in ["advance", "a level", "alevel", "mafiga"]):
        return "AI: Ched alisoma Advance Mafiga."
    elif any(word in swali for word in ["wewe ni nani", "wew ni nan", "jina lako"]):
        return "AI: Mimi ni AI wa Ched. Nimetengenezwa na Fadhili Ched Juma, ametumia akili ndogo tu kunitengeneza 😄"
    elif any(word in swali for word in ["2026", "anasoma", "chuo", "tia"]):
        return "AI: Mwaka 2026 Ched anasoma TIA chuo."
    elif "nambie" in swali:
        return "AI: Nipe story 😄"
    elif any(word in swali for word in ["anapenda", "napenda nini", "hobby", "pool", "ps"]):
        return "AI: Ched anapenda kucheza PS na pool table."
    elif any(word in swali for word in ["uko poa", "mzima", "unaendeleaje", "niaje"]):
        return "AI: Niko poa kabisa, asante. Wewe je, nikusaidie nini kuhusu simu?"
    elif "asante" in swali:
        return "AI: Karibu sana! Ukipenda simu, mpigie Ched: 0616751629"
    elif any(word in swali for word in ["kwaheri", "bye", "baadaye"]):
        return "AI: Kwaheri, karibu tena Ched Mkulungwa Kariakoo!"
    elif any(word in swali for word in ["namba ya ched", "whatsapp", "mawasiliano"]):
        return "AI: Namba ya Ched ni 0616751629. Duka: Ched Mkulungwa, Kariakoo."
    elif "ched" in swali:
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    else:
        return "AI: Samahani, sijaelewa. Jaribu kuuliza: S20, iPhone, Pixel, duka wapi, au umetengenezwa na nani."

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
