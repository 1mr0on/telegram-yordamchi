"""Uy dori-darmonlari ro'yxati (PDF "Домашняя аптечка" asosida, 2026-12-17).
Maydonlar: (nomi, faol modda, guruh, nima uchun, cheklovlar)
Eslatma: bu faqat ma'lumot; dozani shifokor/dorixonachi bilan kelishing."""

GROUPS = {
    "og": ("Og'riq qoldiruvchi, isitma tushiruvchi, spazmolitik", "ogriq isitma harorat spazm bosh ogrigi tish ogrigi"),
    "shamol": ("Shamollash, gripp, yo'tal, virus", "shamollash gripp yotal virus gerpes surunkali"),
    "antib": ("Antibiotik va mikrob/zamburug'ga qarshi", "antibiotik zamburug mikrob infeksiya"),
    "allerg": ("Allergiya va astma", "allergiya astma qichishish buralish nafas"),
    "oshq": ("Oshqozon-ichak", "oshqozon ich ketish qabziyat ko'ngil aynish qusish jig'ildon"),
    "probio": ("Probiotik", "probiotik mikroflora"),
    "jigar": ("Jigar va o't pufagi", "jigar o't"),
    "yurak": ("Yurak, bosim, qon", "bosim yurak qon ketish"),
    "buyrak": ("Buyrak va siydik yo'llari", "buyrak siydik"),
    "asab": ("Asab tizimi, bosh aylanishi", "asab uyqu tinchlantiruvchi bosh aylanish"),
    "gormon": ("Gormonal muvozanat", "gormon"),
    "vit": ("Vitamin va bo'g'imlar", "vitamin bugim temir kamqonlik"),
    "tomchi": ("Tomchi (infuziya) eritmalari", "tomchi eritma"),
    "ukol": ("Ukol va ampulalar", "ukol ampula"),
    "antis": ("Antiseptik va tashqi eritmalar", "antiseptik yara"),
    "burun": ("Burun, ingalyatsiya, suyuq shakllar", "burun ingalyatsiya"),
    "moy": ("Tabiiy moylar", "moy"),
    "yara": ("Yara, yiring, ko'karish uchun malhamlar", "yara yiring kuyish malham kokarish"),
    "gmal": ("Gormonal va kombinatsiyalangan malhamlar", "dermatit ekzema qichima zamburug teri"),
    "tish": ("Tish va og'iz bo'shlig'i", "tish milk stomatit"),
    "koz": ("Ko'z malhamlari", "koz"),
}

MEDS = [
    # --- Og'riq, isitma, spazm
    ("Форсил Light 400 мг", "ибупрофен", "og", "Bosh, tish, mushak og'rig'i, isitma, yallig'lanish", "12 yoshdan (vazn >40 kg). Homiladorlikning 3-trimestrida mumkin emas."),
    ("Ибуклин Леди", "ибупрофен + дротаверин", "og", "Hayz og'rig'i va spazmlar", "Faqat 18+. Bolalar, homilador va emizikli ayollarga mumkin emas."),
    ("Найз 100 мг", "нимесулид", "og", "Kuchli og'riq (tish, bo'g'im, mushak), yallig'lanish", "12 yoshdan. Homilador/emizikli mumkin emas. Nimesil bilan birga ichmang."),
    ("Нимесил (гранулы)", "нимесулид", "og", "Kuchli og'riq (tish, bo'g'im, mushak), yallig'lanish", "12 yoshdan. Homilador/emizikli mumkin emas. Nayz bilan birga ichmang."),
    ("Блокарт В-12 (уколы)", "диклофенак + бетаметазон + B12", "og", "O'tkir bel/bo'g'im og'rig'i, nevralgiya", "Faqat 18+, mushak ichiga. Homilador/emizikli mumkin emas."),
    ("Но-Шпа 40 мг (таблетки)", "дротаверин", "og", "Silliq mushak spazmi (qorin, o't yo'llari, hayz og'rig'i)", "6 yoshdan. Homiladorlikda ehtiyotkorlik bilan, shifokor ruxsati bilan."),
    ("Андипал", "метамизол + папаверин + бендазол + фенобарбитал", "og", "Qon tomir spazmi va yuqori bosimdagi bosh og'rig'i", "Faqat 18+. Bolalar, homilador/emizikli mumkin emas."),
    # --- Shamollash
    ("Терафлю Лимон", "парацетамол + фенирамин + фенилэфрин + вит. C", "shamol", "Gripp va ORVI belgilari (isitma, sovuq qotish, burun bitishi)", "12 yoshdan. Homilador/emizikli mumkin emas."),
    ("Авирол С", "парацетамол + римантадин + лоратадин + вит. C + рутин", "shamol", "Gripp va ORVI davolash", "12 yoshdan. Homilador/emizikli mumkin emas."),
    ("Коделак Нео 50 мг", "бутамират", "shamol", "Quruq, qiynovchi yo'tal (balg'amli yo'talda ishlatilmaydi)", "Tabletka faqat 18+. 1-trimestr va emizishda mumkin emas."),
    ("Ацикловир 200 мг (таблетки)", "ацикловир", "shamol", "Gerpes (lab, teri), belbog'li temiratki, suvchechak", "3 yoshdan. Homilador/emizikli faqat shifokor buyrug'i bilan."),
    ("Ацикловир 5% (крем)", "ацикловир", "shamol", "Lab va teridagi gerpes", "Bolalar va kattalar. Homilador/emizikli ehtiyotkorlik bilan."),
    ("Фурацилин 20 мг", "нитрофурал", "shamol", "Faqat tashqi antiseptik (tomoq chayish, yara yuvish)", "Ichmang. Hamma uchun tashqi qo'llash mumkin."),
    # --- Antibiotik
    ("Ципро 750 мг", "ципрофлоксацин", "antib", "Kuchli antibiotik (og'ir bakterial infeksiyalar)", "Faqat 18+. Homilador/emizikli mumkin emas. (PDF batafsil qismida bor, asosiy 75 talik ro'yxatda yo'q, borligini tekshiring.)"),
    ("Бисептол (суспензия 240 мг/5 мл)", "сульфаметоксазол + триметоприм", "antib", "Nafas, siydik, ichak infeksiyalari", "Bolalar (3-6 oydan, vaznga qarab) va kattalar. Homilador/emizikli mumkin emas."),
    ("Нитроксолин 50 мг", "нитроксолин", "antib", "Siydik yo'llari infeksiyasi (sistit, pielonefrit)", "3 yoshdan. Homilador/emizikli mumkin emas."),
    ("Фуцис 150 мг", "флуконазол", "antib", "Zamburug' (kandidoz, teri va shilliq qavat)", "Kattalar. Homilador/emizikli mumkin emas."),
    ("Флукосер 200 мг/100 мл", "флуконазол", "antib", "Og'ir zamburug' infeksiyasida tomir ichiga (kasalxonada)", "Vazn bo'yicha, faqat shifokor nazoratida. Homilador/emizikli mumkin emas."),
    ("Цефтриаксон-БХФЗ 1 г (3 флакона)", "цефтриаксон", "ukol", "Keng spektrli kuchli antibiotik (ukol/tomchi)", "Doza vaznga qarab. Homilador 2-3 trimestrda shifokor buyrug'i bilan."),
    # --- Allergiya
    ("Зодак 10 мг", "цетиризин", "allerg", "Allergik burun oqishi, qichima, ko'z yallig'lanishi", "6 yoshdan. Homilador/emizikli tavsiya etilmaydi."),
    ("Лоранекс 5 мг", "дезлоратадин", "allerg", "Allergik rinit, qichima (uyquchanlik kam)", "12 yoshdan. Homilador/emizikli mumkin emas."),
    ("Кетотифен", "кетотифен", "allerg", "Allergiya va astma xurujlarining oldini olish", "3 yoshdan. 1-trimestr va emizishda mumkin emas."),
    ("Симонте Плюс (Simonte Plus)", "монтелукаст 10 мг + левоцетиризин 5 мг", "allerg", "Allergik rinit va bronxial astma", "15 yoshdan. Homilador/emizikli mumkin emas."),
    ("Куленто 4 мг (гранулы)", "монтелукаст", "allerg", "Astma va allergik rinitning oldini olish", "Bolalar shakli 6 oydan 5 yoshgacha."),
    ("Сальбутамол (аэрозоль)", "сальбутамол", "allerg", "Bo'g'ilish, bronxospazmni tez bartaraf etish", "2 yoshdan. Homiladorlikda faqat shifokor buyrug'i bilan."),
    ("Эуфиллин 24 мг/мл (ампула)", "аминофиллин", "ukol", "Og'ir bronxospazm (astma, SOKB)", "Faqat shifokor buyrug'i bilan. Homilador/emizikli faqat hayotiy zarurat bo'lsa."),
    # --- Oshqozon-ichak
    ("Нексиум 40 мг", "эзомепразол", "oshq", "Jig'ildon, gastrit, yara, reflyuks (kislotani kamaytiradi)", "12 yoshdan. Homiladorlikda shifokor bilan."),
    ("Нольпаза 40 мг", "пантопразол", "oshq", "Jig'ildon, yara, reflyuks, oshqozonni himoya qilish", "12 yoshdan. Homiladorlikda faqat shifokor buyrug'i bilan."),
    ("Дюспаталин 200 мг", "мебеверин", "oshq", "Ichak spazmi va og'rig'i, bezovta ichak sindromi", "Faqat 18+. Homilador/emizikli tavsiya etilmaydi."),
    ("Допрокин 10 мг", "домперидон", "oshq", "Ko'ngil aynishi, qusish, qorin og'irligi, dam bo'lish", "12 yoshdan (vazn >35 kg). Homilador/emizikli tavsiya etilmaydi."),
    ("Церукал 10 мг", "метоклопрамид", "oshq", "Kuchli ko'ngil aynishi va qusish", "Tabletka faqat 18+. 1-trimestr va emizishda mumkin emas."),
    ("Смекта", "диосмектит", "oshq", "Ich ketishi, zaharlanish, dam bo'lish, jig'ildon", "2 yoshdan. Homilador va emizikli ham ichishi mumkin."),
    ("Атоксил plus", "диоксид кремния + лактулоза", "oshq", "Ovqatdan zaharlanish, intoksikatsiya, ich ketishi (enterosorbent)", "3 yoshdan. Homilador/emizikli shifokor bilan kelishib."),
    ("Лоперамид 2 мг", "лоперамид", "oshq", "Ich ketishini tez to'xtatish (yuqori harorat va qonli axlatda mumkin emas)", "6 yoshdan. 1-trimestr va emizishda mumkin emas."),
    ("Глицерин (свечи 1,24 г)", "глицерол", "oshq", "Qabziyatda surgi shamchasi", "Kattalar dozasi. Homilador/emizikli mumkin (tushish xavfi bo'lmasa)."),
    ("Симетик 150 мл (сироп)", "ромашка, фенхель, анис, зверобой, тысячелистник, девясил", "burun", "Qorin dam bo'lishi va gaz hosil bo'lishi", "Yoshini flakondan tekshiring. Homilador/emizikli tavsiya etilmaydi."),
    ("Nature's Way Primadophilus Bifidus", "бифидо- и лактобактерии", "probio", "Ichak mikroflorasini tiklash (antibiotikdan keyin). Muzlatgichda saqlang", "Kattalar. Bolalar, homilador/emizikli shifokor bilan."),
    ("Урсосан 250 мг / Форте 500 мг", "урсодезоксихолевая кислота", "jigar", "Jigarni himoya qilish, o't pufagi toshlari, o't dimlanishi", "250 mg: 3 yoshdan (vazn >34 kg). 1-trimestrda mumkin emas."),
    # --- Yurak
    ("Телсартан А (80 + 10 мг)", "телмисартан + амлодипин", "yurak", "Yuqori qon bosimini tushirish", "Faqat 18+. Homilador/emizikli uchun qat'iyan mumkin emas."),
    ("Индап 2,5 мг", "индапамид", "yurak", "Siydik haydovchi, bosimni tushirish", "Faqat 18+. Homilador/emizikli mumkin emas."),
    ("Дицинон 250 мг", "этамзилат", "yurak", "Qon to'xtatuvchi (burun, bachadon, milk qon ketishi)", "Shifokor buyrug'i bilan. Homiladorlikda faqat qat'iy ko'rsatma bilan."),
    ("Трава хвоща полевого", "хвощ полевой", "buyrak", "Siydik haydovchi va yallig'lanishga qarshi", "Kattalar. 12 yoshgacha bolalar, homilador/emizikli mumkin emas."),
    # --- Asab
    ("Глицин", "глицин", "asab", "Stressni kamaytirish, uyqu va diqqatni yaxshilash", "3 yoshdan. Yaroqlilik muddatini tekshiring (rasmda 04/2024 edi)."),
    ("Валерианы экстракт 20 мг", "экстракт валерианы", "asab", "Yengil tinchlantiruvchi (stress, uyqu buzilishi)", "12 yoshdan. 1-trimestrda mumkin emas."),
    ("Бетасерк 8 мг", "бетагистин", "asab", "Bosh aylanishi, quloq shang'illashi", "Faqat 18+. Homilador/emizikli tavsiya etilmaydi."),
    ("Puritan's Pride DHEA 50 мг", "дегидроэпиандростерон (DHEA)", "gormon", "Tasdiqlangan DHEA tanqisligida (tahlil bo'yicha)", "Faqat 18+, tahlilga ko'ra. Homilador/emizikli va gormonga bog'liq o'smalarda mumkin emas."),
    # --- Vitamin
    ("Девит-3 50 000 МЕ", "витамин D3 (холекальциферол)", "vit", "Vitamin D kuchli tanqisligini davolash (zarba doza)", "Faqat shifokor sxemasi bo'yicha, har kuni ichilmaydi."),
    ("Ферниксил", "железо + вит. C + фолиевая кислота + B12", "vit", "Temir tanqisligi kamqonligini davolash", "Tasdiqlangan temir tanqisligida. Homilador/emizikli ham mumkin."),
    ("Артрофлекс", "коллаген, глюкозамин, хондроитин, МСМ, гиалурон", "vit", "Bo'g'im, tog'ay va paylarni qo'llab-quvvatlash", "18+. Homilador/emizikli tavsiya etilmaydi."),
    # --- Tomchi/ukol
    ("Натрия хлорид 0,9% / Изотоник", "физраствор", "tomchi", "Dorilarni suyultirish, suyuqlik to'ldirish, burun/yara yuvish", "Shifokor buyrug'i bilan. Hamma uchun."),
    ("Сукцинасол 250 мл", "сукцинатный электролитный раствор", "tomchi", "Zaharlanish va suv-tuz muvozanati buzilganda tomchi", "Faqat shifokor buyrug'i bilan."),
    ("Но-Шпа 40 мг/2 мл (ампулы)", "дротаверин", "ukol", "Kuchli spazm (buyrak/o't toshi, qorin og'rig'i)", "Kattalar. Homiladorlikda ehtiyotkorlik bilan."),
    ("Диклоберл (ампулы)", "диклофенак", "ukol", "Kuchli bel/bo'g'im og'rig'i, o'tkir yallig'lanish", "Faqat 18+. Homilador/emizikli mumkin emas."),
    ("Новокаин (пластиковые ампулы)", "прокаин", "ukol", "Mahalliy og'riqsizlantirish, antibiotikni suyultirish", "12 yoshdan, allergiya sinovi kerak."),
    ("Кальция глюконат 10 мл (амп.)", "кальция глюконат", "ukol", "Kaltsiy to'ldirish, allergiyada yordamchi", "Tomir ichiga. Homiladorlikda shifokor buyrug'i bilan."),
    ("Натрия тиосульфат 300 мг/мл", "натрия тиосульфат", "ukol", "Zaharlanishda detoksikatsiya, og'ir allergik reaksiyalar", "Shifokor sxemasi bo'yicha. Homiladorlikda faqat qat'iy ko'rsatma bilan."),
    ("Декасан 0,2 мг/мл (раствор)", "декаметоксин", "antis", "Yara yuvish, tomoq chayish, nebulayzer bilan ingalyatsiya", "Hamma uchun (mahalliy/ingalyatsiya)."),
    ("Перекись водорода 3%", "перекись водорода", "antis", "Mayda yara va tirnalishni birlamchi ishlash", "Tashqi. Nur Farm flakonining muddatini (12/2025) tekshiring."),
    ("Спирт этиловый 70%", "этанол", "antis", "Teri va asboblarni dezinfeksiya qilish", "Tashqi. Ochiq yara va shilliq qavatga surtmang."),
    ("Филукарцин (Filucarsin)", "фенол + резорцин + борная кислота", "antis", "Fukorsin analogi: yiringcha, yara, teri zamburug'iga", "Faqat kattalar, kichik joyga. Bolalar, homilador/emizikli mumkin emas."),
    ("Назисофт (Nasisoft)", "физраствор 0,9% + гиалуроновая кислота", "burun", "Burunni namlash/yuvish, nebulayzer ingalyatsiyasi", "Hamma uchun, jumladan homilador/emizikli."),
    # --- Moylar
    ("Облепиховое масло (Chakanda)", "облепиха", "moy", "Teri va shilliq qavat bitishi (kuyish, yoriq)", "Tashqi. Ichishda homiladorlik va o't pufagi kasalida ehtiyot bo'ling."),
    ("Гвоздичное масло (Hemani)", "гвоздика", "moy", "Aromaterapiya, massaj, tish og'rig'ida (suyultirib)", "Kattalar, tashqi. Bolalar va homilador uchun tavsiya etilmaydi."),
    ("Маковое масло (Ersağ)", "маковое масло", "moy", "Teri va soch parvarishi", "Kattalar. Homilador/emizikli va bolalar faqat tashqi, allergiya bo'lmasa."),
    # --- Malhamlar
    ("Бепантен (мазь)", "декспантенол 5%", "yara", "Ishqalanish, kuyish, yoriq, quruq teri", "Hamma uchun (bolalar, homilador, emizikli ham)."),
    ("Левомеколь (мазь)", "хлорамфеникол + метилурацил", "yara", "Yiringli yara, kesilish, kuyish, teri yallig'lanishi", "1-3 yoshdan. Homilador/emizikli faqat kichik joyga, shifokor bilan."),
    ("Линимент по Вишневскому", "берёзовый дёготь + ксероформ", "yara", "Furunkul, uzoq bitmaydigan yara, yotoq yara", "Shifokor sxemasi bo'yicha. Homiladorlikda ehtiyotkorlik bilan."),
    ("Стрептоцид растворимый 5%", "сульфаниламид", "yara", "Infeksiyalangan yara, yara-yaralar, kuyish, yiringcha", "3 yoshdan. Homilador/emizikli mumkin emas."),
    ("Бадяга (гель)", "порошок бадяги", "yara", "Ko'karish, ezilish (so'rilishni tezlatadi)", "Kattalar va o'smirlar. Ochiq yarada ishlatmang."),
    ("Целестодерм-В 0,1%", "бетаметазон", "gmal", "Kuchli qichima, allergik dermatit, ekzema, psoriaz", "6 oydan, qisqa kurs, yuz va yaraga emas. Homilador/emizikli shifokor bilan."),
    ("Флуцинар (мазь)", "флуоцинолона ацетонид", "gmal", "Allergik/yallig'li toshmalar, ekzema, dermatit, psoriaz", "2 yoshdan, qisqa kurs. 1-trimestrda mumkin emas."),
    ("Гентридерм (крем 20 г)", "беклометазон + гентамицин + клотримазол", "gmal", "Infeksiyali dermatit va ekzema, teri zamburug'i", "2 yoshdan, ochiq yaraga emas. Homiladorlikda faqat qat'iy ko'rsatma bilan."),
    ("Метрогил Дента (гель)", "метронидазол + хлоргексидин", "tish", "Milk yallig'lanishi va qonashi, stomatit", "6-18 yoshdan (yo'riqnomaga qarang). 1-trimestrda mumkin emas."),
    ("Орасор / Orasore (гель)", "холина салицилат + лидокаин", "tish", "Og'iz yarachalarida tez og'riqsizlantirish", "12 yoshdan, yutmang. Homilador/emizikli shifokor bilan."),
    ("Неладекс (глазная мазь)", "дексаметазон + неомицин + полимиксин B", "koz", "Ko'zning bakterial yallig'lanishi (konyunktivit, blefarit)", "Kattalar; bolalarga faqat ko'z shifokori. Homilador/emizikli tavsiya etilmaydi."),
    ("Гидрокортизон 0,5% (глазная мазь)", "гидрокортизон", "koz", "Qovoq va ko'zning allergik/infeksiyasiz yallig'lanishi", "Kattalar. Homilador/emizikli mumkin emas."),
]

NOTES = (
    "Eslatma: bir xil faol moddali dorilarni birga ichmang — Nayz va Nimesil (nimesulid); "
    "Forsil Light va Ibuklin Ledi (ibuprofen); No-Shpa va Ibuklin Ledi (drotaverin). "
    "Aniqlanmagan: 5 ta kichik shaffof ampula va 1 ta qora flakon (belgisi o'qilmaydi)."
)
