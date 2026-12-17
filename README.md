# Shaxsiy yordamchi Telegram bot

## Imkoniyatlar
- Har kuni kun tartibi bo'yicha eslatmalar (vaqti kelganda xabar)
- Ertalab (06:35): kun rejasi + bugungi ratsion + ertalabki mashq + onam rejasi
- Kechqurun (21:45): kechki mashq + kun qaydlarini yozishga eslatma
- Qaydlar: istalgan oddiy xabar qayd bo'lib saqlanadi
- Vazn kuzatuvi (o'zim va onam uchun)
- 7 kunlik aylanma ratsion va mashqlar (`content.py` da o'zgartiriladi)
- Faqat egasi (birinchi /start bosgan odam) ishlata oladi

## 1. Bot yaratish
1. Telegramda @BotFather ga yozing → `/newbot` → nom bering.
2. Berilgan TOKEN ni saqlang (hech kimga bermang).

## 2. Ishga tushirish (kompyuterda sinash)
```
pip install -r requirements.txt
BOT_TOKEN=sizning_token python bot.py        # Windows: set BOT_TOKEN=... && python bot.py
```
Kompyuter o'chsa bot ham to'xtaydi — doimiy ishlashi uchun serverga qo'ying (3-band).

## 3. Doimiy ishlashi uchun (Railway)
1. Fayllarni GitHub repozitoriyga yuklang.
2. railway.com → New Project → Deploy from GitHub.
3. Variables: `BOT_TOKEN` = token, `DB_PATH` = `/data/data.db`.
4. Volume qo'shing, `/data` ga ulang (qaydlar o'chib ketmasligi uchun).

## Buyruqlar
/bugun, /reja, /qosh 07:00 matn, /ochir 3, /ovqat, /mashq, /ona, /qayd matn, /qaydlar, /hafta,
/vazn 82.5, /ona_vazn 90, /vaznlar, /vaqt 06:30 21:45, /ona_ochir, /ona_yoq
