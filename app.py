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
    else:
        st.write("AI: Samahani, sijaelewa. Uliza kuhusu S20, S10 au Pixel")
