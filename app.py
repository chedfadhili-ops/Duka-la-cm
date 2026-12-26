import streamlit as st
import re
from datetime import datetime, timezone, timedelta

st.title("Ched Mkulungwa")
st.write("Karibu dukani Kariakoo. Uliza kuhusu simu, au kuhusu Ched.")

def jibu(swali):
    s = swali.lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = " " + " ".join(s.split()) + " "
    muda_tz = datetime.now(timezone(timedelta(hours=3)))

    def ina(*maneno):
        return any(word in s for word in maneno)

    if ina("tengenez", "kutengeneza", "alikutengeneza", "creator"):
        return "AI: Mimi ni robot niliyetengenezwa na Ched. Jina lake kamili ni Fadhili Ched Juma, maarufu kama Ched Mkulungwa. Ametumia akili ndogo tu kunitengeneza 😄"
    elif ina("ched nan", "ched ni nan", "fadhili nan", "mmiliki", "boss nan", "mwenye duka"):
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye mmiliki wa duka na ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    elif ina("we nan", "ww nan", "wewe nan", "we ni nan", "unaitwa", "jina lako", "jina gan", "nani wewe", "nan wewe", "wew nan", "robot") or s.strip() in ["nan", "nani"]:
        return "AI: Mimi ni robot niliyetengenezwa na Ched."
    elif ina("saa ngapi", "muda", "saa gan"):
        return f"AI: Saa hizi ni {muda_tz.strftime('%I:%M %p')} kwa muda wa Tanzania."
    elif ina("tarehe", "leo ni siku", "siku gan leo", "mwaka gan"):
        return f"AI: Leo ni tarehe {muda_tz.strftime('%d/%m/%Y')}."
    elif ina("utani", "chekesha", "nichekeshe", "joke"):
        return "AI: Kwa nini simu ilienda kwa daktari? Kwa sababu ilikuwa na virus 😂"
    elif ina("story", "hadithi", "simulia"):
        return "AI: Hapo zamani, Ched alitumia akili ndogo tu kunitengeneza, sasa mimi najibu maswali ya watu Kariakoo 😄 Mwisho."
    elif ina("simba", "yanga", "mpira", "timu"):
        return "AI: Mimi ni robot wa Ched, sina timu 😄 Wewe unashabikia timu gani, Simba au Yanga?"
    elif ina("umekula", "umekula nn", "chakula", "njaa", "unapenda kula"):
        return "AI: Mimi ni robot, sikuli 😄 Wewe umekula nini leo?"
    elif ina("umechoka", "uchovu", "umelala", "usingizi"):
        return "AI: Mimi sichoki, niko macho masaa 24 😄 Wewe umepumzika?"
    elif ina("unapenda nn", "unapenda nini", "hobby yako"):
        return "AI: Napenda kujibu maswali na kumsaidia Ched dukani Kariakoo."
    elif ina("uko wapi", "upo wapi", "unaishi wapi"):
        return "AI: Mimi niko hapa hapa kwenye simu yako 😄 Duka la Ched lipo Kariakoo."
    elif ina("unaweza nn", "unaweza nini", "msaada", "help", "nisaidie"):
        return "AI: Naweza kujibu kuhusu Ched, bei za simu, duka lilipo, na mazungumzo ya kawaida. Jaribu: we nan, mambo, bei ya simu, niambie utani."
    elif ina("nakupenda", "nakupend", "love you", "mpenzi"):
        return "AI: Asante sana 😊 Mimi ni robot wa Ched, rafiki yako wa dukani."
    elif ina("rafiki", "tunaweza kuwa marafiki"):
        return "AI: Kabisa, sisi ni marafiki sasa 😊"
    elif ina("pole", "naumwa", "sijisikii vizuri", "mgonjwa"):
        return "AI: Pole sana 😔 Pumzika, kunywa maji, ukizidiwa mwone daktari."
    elif ina("hongera", "nimefaulu", "nimeshinda"):
        return "AI: Hongera sana! 🎉 Ched angefurahi kusikia hivyo."
    elif ina("hali ya hewa", "mvua", "joto", "baridi"):
        return "AI: Sina macho ya kuona nje 😄 Huko ulipo kuna joto au mvua?"
    elif ina("habari za asubuhi", "asubuhi njema"):
        return "AI: Habari za asubuhi! Karibu Ched Mkulungwa Kariakoo ☀️"
    elif ina("habari za mchana", "mchana mwema"):
        return "AI: Habari za mchana! Umekula? Karibu dukani 😊"
    elif ina("habari za jioni", "jioni njema"):
        return "AI: Habari za jioni! Karibu Ched Mkulungwa Kariakoo 🌇"
    elif ina("usiku mwema", "lala salama", "good night"):
        return "AI: Usiku mwema, lala salama 🌙 Mimi nitakuwa hapa ukiamka."
    elif ina("niko poa", "nipo poa", "sijambo", "mimi mzima", "niko vizuri"):
        return "AI: Vizuri sana kusikia hivyo 😊 Unatafuta simu leo au tunachat tu?"
    elif s.strip() in ["sawa", "ok", "okay", "poa", "freshi", "fresh"]:
        return "AI: Sawa kabisa 😊"
    elif s.strip() in ["ndio", "ndiyo", "yeah", "yap"]:
        return "AI: Basi vizuri 😄"
    elif s.strip() in ["hapana", "hapna", "no", "la"]:
        return "AI: Sawa, hakuna shida 😊"
    elif ina("samahani", "nisamehe", "sorry"):
        return "AI: Hakuna shida kabisa, umesamehewa 😊"
    elif ina("karibu", "welcome"):
        return "AI: Asante, nawe karibu sana Ched Mkulungwa Kariakoo!"
    elif ina("sababu", "kwanini", "kwann", "kazi yako", "unafanya nn", "unafanya nini"):
        return "AI: Nimetengenezwa kusaidia kujibu maswali kwa ajili ya Ched, hasa kuhusu simu na duka lake Ched Mkulungwa lililopo Kariakoo."
    elif ina("mjinga", "fala", "mpumbavu", "takataka", "pumbavu", "mjing"):
        return "AI: Asante 😊"
    elif ina("habari", "mambo", "vipi", "niaje", "hello", "mzima", "shikamoo", "za kwako", "upo", "poa", "oyaa", "oya"):
        return "AI: Poa sana! Karibu Ched Mkulungwa, Kariakoo. Unatafuta simu gani leo?"
    elif ina("anaishi", "morogoro", "nyumbani", "anatoka"):
        return "AI: Ched anaishi Morogoro."
    elif ina("o level", "olevel", "tushikamane"):
        return "AI: Ched alisoma O-Level Tushikamane."
    elif ina("advance", "a level", "alevel", "mafiga"):
        return "AI: Ched alisoma Advance Mafiga."
    elif ina("2026", "anasoma", "unasoma", "chuo", "tia", "shule", "masomo"):
        return "AI: Mwaka 2026 Ched anasoma TIA chuo. O-Level alisoma Tushikamane, Advance Mafiga."
    elif ina("umri", "miaka", "kazaliwa", "tarehe ya kuzaliwa"):
        return "AI: Hilo Ched hajaniambia bado 😄 Muulize mwenyewe: 0616751629"
    elif "nambie" in s:
        return "AI: Nipe story 😄"
    elif ina("anapenda", "napenda", "hobby", "pool", "ps", "michezo", "game"):
        return "AI: Ched anapenda kucheza PS na pool table."
    elif ina("s20", "samsung"):
        return "AI: Samsung S20: 450,000 TZS. Mpigie Ched: 0616751629"
    elif ina("iphone", "iphon", "apple"):
        return "AI: iPhone 12: 850,000 TZS. Mpigie Ched: 0616751629"
    elif ina("pixel", "google"):
        return "AI: Pixel 7 Pro: 1,100,000 TZS. Mpigie Ched: 0616751629"
    elif ina("bei", "ngapi", "sh ngap", "simu", "nunua", "nataka", "nahitaji", "zilizopo", "mnauza", "unauza"):
        return "AI: Simu zilizopo: Samsung S20 450,000 TZS, iPhone 12 850,000 TZS, Pixel 7 Pro 1,100,000 TZS. Mpigie Ched: 0616751629"
    elif ina("wapi", "kariakoo", "duka", "mko wap", "location", "sehemu"):
        return "AI: Duka la Ched Mkulungwa lipo Kariakoo, Dar es Salaam."
    elif ina("asante", "sante", "shukran", "ahsante"):
        return "AI: Karibu sana! Ukipenda simu, mpigie Ched: 0616751629"
    elif ina("kwaheri", "bye", "baadaye", "tutaonana"):
        return "AI: Kwaheri, karibu tena Ched Mkulungwa Kariakoo!"
    elif ina("namba", "whatsapp", "mawasiliano", "mpigie", "simu yako", "contact"):
        return "AI: Namba ya Ched ni 0616751629. Duka: Ched Mkulungwa, Kariakoo."
    elif "ched" in s:
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    else:
        return "AI: Samahani, sijaelewa bado. Jaribu: we nan, mambo, umekula, niambie utani, bei ya simu, au mko wapi."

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
