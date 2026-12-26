import streamlit as st
import re
from datetime import datetime, timezone, timedelta

st.title("Ched Mkulungwa")
st.write("Karibu dukani Kariakoo. Uliza bei ya simu yoyote, kuhusu Ched, au chati nami.")
st.link_button("💬 Agiza kwa WhatsApp", "https://wa.me/255616751629?text=Habari%20Ched,%20nataka%20simu")

SIMU = {
    "iphone 18 pro max": 4430000, "iphone 18 pro": 3819000, "iphone 17 pro max": 3200000,
    "iphone 17": 2300000, "iphone 16 pro max": 2150000, "iphone 16 pro": 1950000,
    "iphone 16": 1730000, "iphone 15 pro max": 1990000, "iphone 15 pro": 1700000,
    "iphone 15": 1300000, "iphone 14 pro max": 1380000, "iphone 14 pro": 1300000,
    "iphone 14": 1100000, "iphone 13 pro max": 1250000, "iphone 13 pro": 1200000,
    "iphone 13": 950000, "iphone 12 pro max": 950000, "iphone 12 pro": 900000,
    "iphone 12": 850000, "iphone 11 pro max": 750000, "iphone 11 pro": 680000,
    "iphone 11": 460000, "iphone xr": 420000, "iphone x": 380000,
    "s26 ultra": 2700000, "s26": 2300000, "s25 ultra": 2550000, "s25": 1500000,
    "s24 ultra": 1950000, "s24": 1250000, "s23 ultra": 1600000, "s23": 1000000,
    "s22 ultra": 950000, "s22": 700000, "s21 ultra": 820000, "s21": 620000,
    "s20 ultra": 650000, "s20": 450000, "s10": 350000,
    "a56": 950000, "a55": 850000, "a36": 750000, "a35": 700000, "a27": 780000,
    "a26": 650000, "a25": 600000, "a17": 480000, "a16": 350000, "a15": 380000,
    "a14": 320000, "a13": 300000, "a07": 350000, "a06": 280000, "a05": 250000,
    "pixel 10 pro": 1990000, "pixel 9 pro": 1700000, "pixel 9": 1400000,
    "pixel 8 pro": 1300000, "pixel 8": 1000000, "pixel 7 pro": 1100000,
    "pixel 7a": 570000, "pixel 7": 750000, "pixel 6 pro": 780000,
    "pixel 6a": 530000, "pixel 6": 460000,
    "spark 20 pro": 420000, "spark 20": 350000, "spark 10": 300000,
    "camon 30": 550000, "camon 20": 450000, "pop 8": 250000, "pop 7": 220000,
    "hot 40 pro": 450000, "hot 40i": 330000, "hot 40": 380000, "hot 30": 350000,
    "note 40": 600000, "note 30": 500000, "smart 8": 280000, "smart 7": 250000,
    "itel a70": 250000, "itel a50": 220000, "itel p40": 280000,
    "redmi note 13": 550000, "redmi 13c": 350000, "redmi a3": 280000,
}
VIFAA = {"cover": 10000, "protector": 10000, "charger": 20000, "chaja": 20000,
         "earphones": 15000, "airpods": 45000, "powerbank": 35000, "usb": 10000}

def orodha():
    return "AI: Bei zetu:\n" + "\n".join(f"{j.title()}: {b:,} TZS" for j, b in SIMU.items()) + "\nMpigie Ched: 0616751629"

def jibu(swali):
    s = re.sub(r"[^a-z0-9 ]", " ", swali.lower())
    s = " " + " ".join(s.split()) + " "
    muda_tz = datetime.now(timezone(timedelta(hours=3)))
    def ina(*m): return any(w in s for w in m)

    for jina in sorted(SIMU, key=len, reverse=True):
        if jina in s:
            return f"AI: {jina.title()} ni {SIMU[jina]:,} TZS. Warranty miezi 6. Mpigie Ched: 0616751629"
    for jina, bei in VIFAA.items():
        if jina in s:
            return f"AI: {jina.title()} ni {bei:,} TZS. Mpigie Ched: 0616751629"
    if ina("warranty", "waranti", "dhamana"):
        return "AI: Simu zetu zina warranty ya miezi 6. Ikipata shida ya kiwanda tunakusaidia."
    if ina("mnafungua", "mnafunga", "saa za duka", "muda wa duka", "jumapili"):
        return "AI: Duka linafunguliwa saa 2 asubuhi, linafungwa saa 2 usiku, Jumatatu mpaka Jumamosi. Jumapili tunapumzika."
    if ina("delivery", "usafiri", "mikoani", "mnapeleka"):
        return "AI: Delivery ipo Dar na mikoani. Mpigie Ched 0616751629 akuambie gharama ya ulipo."
    if ina("malipo", "mpesa", "m pesa", "tigo pesa", "lipa polepole", "mkopo"):
        return "AI: Tunachukua cash, M-Pesa na Tigo Pesa. Kuhusu lipa polepole mpigie Ched: 0616751629"
    if ina("top up", "topup", "kubadilisha simu", "exchange"):
        return "AI: Top up ipo. Leta simu yako ya zamani, ongeza pesa, chukua mpya. Mpigie Ched: 0616751629"
    if ina("tengenez", "kutengeneza", "alikutengeneza", "creator"):
        return "AI: Mimi ni robot niliyetengenezwa na Ched. Jina lake kamili ni Fadhili Ched Juma, maarufu kama Ched Mkulungwa. Ametumia akili ndogo tu kunitengeneza 😄 Duka lake linaitwa Ched Mkulungwa, lipo Kariakoo. Simu/WhatsApp: 0616751629"
    if ina("ched nan", "ched ni nan", "fadhili nan", "mmiliki", "boss nan", "mwenye duka"):
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye mmiliki wa duka na ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    if ina("we nan", "ww nan", "wewe nan", "we ni nan", "unaitwa", "jina lako", "jina gan", "nani wewe", "nan wewe", "wew nan", "robot") or s.strip() in ["nan", "nani"]:
        return "AI: Mimi ni robot niliyetengenezwa na Ched."
    if ina("sababu", "kwanini", "kwann", "kazi yako", "unafanya nn", "unafanya nini"):
        return "AI: Nimetengenezwa kusaidia kujibu maswali kwa ajili ya Ched, hasa kuhusu simu na duka lake Ched Mkulungwa lililopo Kariakoo."
    if ina("saa ngapi", "saa gan"):
        return f"AI: Saa hizi ni {muda_tz.strftime('%I:%M %p')} kwa muda wa Tanzania."
    if ina("tarehe", "leo ni siku", "siku gan leo", "mwaka gan"):
        return f"AI: Leo ni tarehe {muda_tz.strftime('%d/%m/%Y')}."
    if ina("utani", "chekesha", "nichekeshe", "joke"):
        return "AI: Kwa nini simu ilienda kwa daktari? Kwa sababu ilikuwa na virus 😂"
    if ina("story", "hadithi", "simulia"):
        return "AI: Hapo zamani, Ched alitumia akili ndogo tu kunitengeneza, sasa mimi najibu maswali ya watu Kariakoo 😄 Mwisho."
    if ina("simba", "yanga", "mpira", "timu"):
        return "AI: Mimi ni robot wa Ched, sina timu 😄 Wewe unashabikia timu gani, Simba au Yanga?"
    if ina("umekula", "chakula", "njaa", "unapenda kula"):
        return "AI: Mimi ni robot, sikuli 😄 Wewe umekula nini leo?"
    if ina("umechoka", "uchovu", "umelala", "usingizi"):
        return "AI: Mimi sichoki, niko macho masaa 24 😄 Wewe umepumzika?"
    if ina("unapenda nn", "unapenda nini", "hobby yako"):
        return "AI: Napenda kujibu maswali na kumsaidia Ched dukani Kariakoo."
    if ina("uko wapi", "upo wapi", "unaishi wapi"):
        return "AI: Mimi niko hapa hapa kwenye simu yako 😄 Duka la Ched lipo Kariakoo."
    if ina("unaweza nn", "unaweza nini", "msaada", "help", "nisaidie"):
        return "AI: Naweza kujibu kuhusu Ched, bei za simu zote, warranty, muda wa duka, na mazungumzo ya kawaida. Jaribu: we nan, bei ya A15, niambie utani."
    if ina("nakupenda", "nakupend", "love you", "mpenzi"):
        return "AI: Asante sana 😊 Mimi ni robot wa Ched, rafiki yako wa dukani."
    if ina("rafiki", "marafiki"):
        return "AI: Kabisa, sisi ni marafiki sasa 😊"
    if ina("pole", "naumwa", "sijisikii vizuri", "mgonjwa"):
        return "AI: Pole sana 😔 Pumzika, kunywa maji, ukizidiwa mwone daktari."
    if ina("hongera", "nimefaulu", "nimeshinda"):
        return "AI: Hongera sana! 🎉 Ched angefurahi kusikia hivyo."
    if ina("hali ya hewa", "mvua", "joto", "baridi"):
        return "AI: Sina macho ya kuona nje 😄 Huko ulipo kuna joto au mvua?"
    if ina("habari za asubuhi", "asubuhi njema"):
        return "AI: Habari za asubuhi! Karibu Ched Mkulungwa Kariakoo ☀️"
    if ina("habari za mchana", "mchana mwema"):
        return "AI: Habari za mchana! Umekula? Karibu dukani 😊"
    if ina("habari za jioni", "jioni njema"):
        return "AI: Habari za jioni! Karibu Ched Mkulungwa Kariakoo 🌇"
    if ina("usiku mwema", "lala salama", "good night"):
        return "AI: Usiku mwema, lala salama 🌙 Mimi nitakuwa hapa ukiamka."
    if ina("niko poa", "nipo poa", "sijambo", "mimi mzima", "niko vizuri"):
        return "AI: Vizuri sana kusikia hivyo 😊 Unatafuta simu leo au tunachat tu?"
    if s.strip() in ["sawa", "ok", "okay", "poa", "freshi", "fresh"]:
        return "AI: Sawa kabisa 😊"
    if s.strip() in ["ndio", "ndiyo", "yeah", "yap"]:
        return "AI: Basi vizuri 😄"
    if s.strip() in ["hapana", "hapna", "no", "la"]:
        return "AI: Sawa, hakuna shida 😊"
    if ina("samahani", "nisamehe", "sorry"):
        return "AI: Hakuna shida kabisa, umesamehewa 😊"
    if ina("karibu", "welcome"):
        return "AI: Asante, nawe karibu sana Ched Mkulungwa Kariakoo!"
    if ina("mjinga", "fala", "mpumbavu", "takataka", "pumbavu", "mjing"):
        return "AI: Asante 😊"
    if ina("habari", "mambo", "vipi", "niaje", "hello", "mzima", "shikamoo", "za kwako", "upo", "poa", "sasa hv", "oyaa", "oya"):
        return "AI: Poa sana! Karibu Ched Mkulungwa, Kariakoo. Unatafuta simu gani leo?"
    if ina("anaishi", "unaishi", "morogoro", "nyumbani", "anatoka", "unotoka"):
        return "AI: Ched anaishi Morogoro."
    if ina("o level", "olevel", "tushikamane"):
        return "AI: Ched alisoma O-Level Tushikamane."
    if ina("advance", "a level", "alevel", "mafiga"):
        return "AI: Ched alisoma Advance Mafiga."
    if ina("2026", "anasoma", "unasoma", "chuo", "tia", "shule", "masomo"):
        return "AI: Mwaka 2026 Ched anasoma TIA chuo. O-Level alisoma Tushikamane, Advance Mafiga."
    if ina("umri", "miaka", "kazaliwa", "tarehe ya kuzaliwa"):
        return "AI: Hilo Ched hajaniambia bado 😄 Muulize mwenyewe: 0616751629"
    if "nambie" in s:
        return "AI: Nipe story 😄"
    if ina("anapenda", "napenda", "hobby", "pool", "ps", "michezo", "game"):
        return "AI: Ched anapenda kucheza PS na pool table."
    if ina("bei zote", "orodha", "simu zote", "mnauza nn", "mnauza nini"):
        return orodha()
    if ina("samsung"):
        return "AI: Samsung: A05 250,000, A15 380,000, A16 350,000, A56 950,000, S20 450,000, S21 620,000, S23 1,000,000, S24 Ultra 1,950,000 TZS. Unataka ipi?"
    if ina("iphone", "iphon", "apple"):
        return "AI: iPhone: 11 ni 460,000, 12 ni 850,000, 13 ni 950,000, 14 Pro Max 1,380,000, 15 ni 1,300,000, 16 Pro Max 2,150,000 TZS. Unataka ipi?"
    if ina("pixel", "google"):
        return "AI: Pixel: 6a 530,000, 7a 570,000, 7 Pro 1,100,000, 8 Pro 1,300,000 TZS. Unataka ipi?"
    if ina("tecno"):
        return "AI: Tecno: Pop 8 250,000, Spark 20 350,000, Camon 30 550,000 TZS."
    if ina("infinix"):
        return "AI: Infinix: Smart 8 280,000, Hot 40i 330,000, Note 40 600,000 TZS."
    if ina("bei", "ngapi", "sh ngap", "simu", "nunua", "nataka", "nahitaji", "zilizopo", "mnauza", "unauza"):
        return "AI: Niambie jina la simu, mfano: A15, iPhone 11, S21, Spark 20. Au andika: bei zote"
    if ina("wapi", "kariakoo", "duka", "mko wap", "location", "sehemu"):
        return "AI: Duka la Ched Mkulungwa lipo Kariakoo, Dar es Salaam. Linafunguliwa saa 2 asubuhi mpaka saa 2 usiku."
    if ina("asante", "sante", "shukran", "ahsante"):
        return "AI: Karibu sana! Ukipenda simu, mpigie Ched: 0616751629"
    if ina("kwaheri", "bye", "baadaye", "tutaonana"):
        return "AI: Kwaheri, karibu tena Ched Mkulungwa Kariakoo!"
    if ina("namba", "whatsapp", "mawasiliano", "mpigie", "simu yako", "contact"):
        return "AI: Namba ya Ched ni 0616751629. Duka: Ched Mkulungwa, Kariakoo."
    if "ched" in s:
        return "AI: Ched ni Fadhili Ched Juma, au Ched Mkulungwa. Ndiye aliyenitengeneza, ametumia akili ndogo tu 😄 Anaishi Morogoro, anasoma TIA, anapenda PS na pool table."
    return "AI: Samahani, sijaelewa bado. Jaribu: we nan, mambo, bei ya A15, warranty, umekula, au bei zote."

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
