"""Ratsion va mashq matnlari. Indeks 0 = Dushanba ... 6 = Yakshanba. Bemalol o'zgartiring."""

MEALS = [
    {"Nonushta": "Suli bo'tqasi (sutda) + banan + 1 qoshiq yong'oq", "Tushlik": "Mosh-xo'rda + salat", "Tamaddi": "Qatiq + olma", "Kechki": "Tovuq go'shti (qaynatilgan) + grechka + sabzavot"},
    {"Nonushta": "2 ta tuxum (qovurilmagan) + qora non + bodring-pomidor", "Tushlik": "Sho'rva (mol go'shti) + salat", "Tamaddi": "Tvorog + mayiz", "Kechki": "Baliq (pishirilgan) + guruch + salat"},
    {"Nonushta": "Tvorog + asal + yong'oq", "Tushlik": "Dimlama", "Tamaddi": "Kefir + 2 ta xurmo", "Kechki": "Tovuq sho'rva + qora non"},
    {"Nonushta": "Omlet sabzavot bilan + qora non", "Tushlik": "Palov (kichik porsiya) + achchiq-chuchuk salat", "Tamaddi": "Olma + bir hovuch bodom", "Kechki": "Yasmiq sho'rva + salat"},
    {"Nonushta": "Guruchli sutli bo'tqa + meva", "Tushlik": "Lag'mon (kam yog'li) yoki manti 4-5 ta", "Tamaddi": "Qatiq", "Kechki": "Kurka/tovuq + qovoq + salat"},
    {"Nonushta": "Tuxum + pishloq + qora non + choy", "Tushlik": "Moshkichiri + qatiq", "Tamaddi": "Meva (mavsumiy)", "Kechki": "Baliq + kartoshka (qaynatilgan) + salat"},
    {"Nonushta": "Suli bo'tqasi + quritilgan meva", "Tushlik": "Shashlik (2 six, mol/tovuq) + ko'p salat", "Tamaddi": "Kefir", "Kechki": "Yengil: tvorog yoki sabzavotli sho'rva"},
]

MOM_MEALS = [
    {"Nonushta": "Suli bo'tqasi (suvda yoki yog'siz sutda) + yarim olma", "Tushlik": "Mosh-xo'rda (kichik kosa) + ko'p salat", "Tamaddi": "1 stakan yog'siz qatiq", "Kechki (19:00 gacha)": "Qaynatilgan tovuq ko'kragi + sabzavot"},
    {"Nonushta": "1 tuxum + bodring-pomidor + 1 tilim qora non", "Tushlik": "Sho'rva (yog'i olingan) + salat", "Tamaddi": "Yog'siz tvorog 100 g", "Kechki (19:00 gacha)": "Bug'da pishgan baliq + salat"},
    {"Nonushta": "Tvorog + bir oz meva", "Tushlik": "Dimlama (kartoshkasi kam, sabzavoti ko'p)", "Tamaddi": "Olma", "Kechki (19:00 gacha)": "Tovuq sho'rva (non o'rniga sabzavot)"},
    {"Nonushta": "Sabzavotli omlet (1-2 tuxum)", "Tushlik": "Palov — 5-6 qoshiq + katta salat", "Tamaddi": "Kefir 1%", "Kechki (19:00 gacha)": "Yasmiq sho'rva"},
    {"Nonushta": "Grechka bo'tqa + qatiq", "Tushlik": "Manti 3 ta (bug'da) + salat", "Tamaddi": "Bir hovuch yong'oq (5-6 dona)", "Kechki (19:00 gacha)": "Kurka/tovuq + qovoq"},
    {"Nonushta": "1 tuxum + pishloq (yupqa) + choy (shakarsiz)", "Tushlik": "Moshkichiri (kichik porsiya) + qatiq", "Tamaddi": "Mavsumiy meva", "Kechki (19:00 gacha)": "Baliq + salat"},
    {"Nonushta": "Suli bo'tqasi + dolchin", "Tushlik": "Go'sht (yog'siz, qaynatilgan) + ko'p salat", "Tamaddi": "Kefir", "Kechki (19:00 gacha)": "Sabzavotli sho'rva"},
]

MOM_TIPS = (
    "Maslahatlar: kuniga 1.5-2 litr suv; shakar, shirinlik, oq non va gazli ichimliklarni kamaytirish; "
    "porsiyani kichik likopchada; asta-sekin, haftasiga 0.3-0.5 kg tashlash xavfsiz. "
    "Qon bosimi, qand yoki bo'g'im muammosi bo'lsa, rejani shifokor bilan kelishing."
)

MORNING_EX = [
    "15-20 daq: 5 daq qizish (joyda yurish, qo'l aylantirish) • 3 aylana: 15 o'tirib-turish, 10 otjimaniya, 30 son planka • 3 daq cho'zilish",
    "20 daq: tez yurish yoki yengil yugurish + 5 daq cho'zilish",
    "15-20 daq: 3 aylana: 20 jumping jack, 12 vypad (har oyoq), 10 otjimaniya, 20 qorin mashqi",
    "15 daq: yoga/cho'zilish — mushuk-sigir, kobra, bola pozasi, oldinga egilish (har biri 1 daq)",
    "20 daq: 4 aylana: 15 o'tirib-turish, 10 burpi, 40 son planka",
    "30-40 daq: ochiq havoda tez yurish yoki velosiped",
    "15 daq: yengil cho'zilish va nafas mashqlari (dam olish kuni)",
]

EVENING_EX = [
    "20 daq: 10 daq yurish + 10 daq cho'zilish",
    "30 daq: kuch mashqi — 4×12 o'tirib-turish, 4×10 otjimaniya, 3×15 ko'prik (glute bridge), 3×40 son planka",
    "15 daq: yengil cho'zilish, uyqudan oldin nafas mashqi (4-7-8)",
    "30-40 daq: kuch mashqi — vypad, otjimaniya, qorin, planka (har biri 4 set)",
    "20 daq: tez yurish",
    "45-60 daq: sport (futbol, suzish, zal) yoki uzoq sayr",
    "15 daq: cho'zilish, keyingi haftani rejalash",
]

MOM_EX = [
    "• 20-30 daq sekin-o'rtacha yurish\n• Stulda o'tirib oyoq ko'tarish 2×10\n• Qo'l aylantirish 2×10",
    "• 10 daq uyda yurish\n• Stuldan turib-o'tirish 2×8\n• Devorga tiralib otjimaniya 2×8\n• Yelka-bo'yin cho'zilish 5 daq",
    "• 30 daq yurish (dam olib bo'lsa ham)\n• Yengil cho'zilish 5 daq",
    "• Stulda o'tirib mashqlar: tizzani ko'tarish 2×10, oyoq uchida turish 2×10, qo'l ko'tarish 2×10\n• 15 daq yurish",
    "• 25-30 daq yurish\n• Chuqur nafas olish 5 daq",
    "• Stuldan turib-o'tirish 2×10\n• Devorga otjimaniya 2×10\n• Yonga oyoq ko'tarish (stulni ushlab) 2×8\n• 15 daq yurish",
    "• Dam olish kuni: 20 daq sayr + yengil cho'zilish",
]
