"""Shaxsiy yordamchi Telegram bot: kun tartibi, eslatmalar, qaydlar, ovqat va mashq takliflari."""
import datetime as dt
import logging
import os
import re
import sqlite3
from zoneinfo import ZoneInfo

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

import ai
import bigfile
import drive
from finder import answer as med_answer, lookup as med_lookup
from medicines import MEDS, NOTES
from content import EVENING_EX, MEALS, MORNING_EX, MOM_EX, MOM_MEALS, MOM_TIPS

TOKEN = os.environ["BOT_TOKEN"]
OWNER_ID = int(os.environ.get("OWNER_ID", "0"))  # 0 = birinchi /start bosgan odam egasi bo'ladi
TZ = ZoneInfo(os.environ.get("TZ_NAME", "Asia/Tashkent"))
DB_PATH = os.environ.get("DB_PATH", "data.db")

DEFAULT_SCHEDULE = [
    ("06:30", "Uyg'onish, 1 stakan iliq suv"),
    ("06:45", "Ertalabki mashq (/mashq)"),
    ("07:30", "Nonushta"),
    ("13:00", "Tushlik"),
    ("16:00", "Yengil tamaddi, suv iching"),
    ("19:00", "Kechki ovqat"),
    ("20:30", "Kechki mashq (/mashq)"),
    ("22:00", "Kun qaydlarini yozish (/qayd)"),
    ("23:00", "Uxlash"),
]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)  # tokenni logga yozmaslik uchun
log = logging.getLogger("bot")


# ---------- Ma'lumotlar bazasi ----------
def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    with db() as con:
        con.executescript(
            """
            CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT);
            CREATE TABLE IF NOT EXISTS schedule(id INTEGER PRIMARY KEY, time TEXT, text TEXT);
            CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, day TEXT, time TEXT, text TEXT);
            """
        )
        if not con.execute("SELECT 1 FROM schedule LIMIT 1").fetchone():
            con.executemany("INSERT INTO schedule(time, text) VALUES(?, ?)", DEFAULT_SCHEDULE)


def get_setting(key, default=None):
    with db() as con:
        row = con.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(key, value):
    with db() as con:
        con.execute("INSERT OR REPLACE INTO settings VALUES(?, ?)", (key, str(value)))


def schedule_rows():
    with db() as con:
        return con.execute("SELECT id, time, text FROM schedule ORDER BY time").fetchall()


def now():
    return dt.datetime.now(TZ)


def owner_chat():
    v = get_setting("owner_chat")
    return int(v) if v else None


def is_owner(update: Update) -> bool:
    uid = update.effective_user.id
    allowed = OWNER_ID or int(get_setting("owner_user", "0") or 0)
    return uid == allowed


# ---------- Matnlar ----------
def day_index():
    return now().weekday()  # 0=Dushanba


DAYS = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]


def meal_text(mom=False):
    menu = (MOM_MEALS if mom else MEALS)[day_index()]
    title = "Onam uchun ratsion" if mom else "Bugungi ratsion"
    lines = [f"🍽 {title} ({DAYS[day_index()]}):"]
    for k, v in menu.items():
        lines.append(f"• {k}: {v}")
    if mom:
        lines.append("\n" + MOM_TIPS)
    return "\n".join(lines)


def exercise_text(kind):
    if kind == "ona":
        return "🚶‍♀️ Onam uchun yengil mashqlar (25-35 daq):\n" + MOM_EX[day_index()]
    src = MORNING_EX if kind == "ertalab" else EVENING_EX
    title = "Ertalabki" if kind == "ertalab" else "Kechki"
    return f"💪 {title} mashq ({DAYS[day_index()]}):\n" + src[day_index()]


def schedule_text():
    rows = schedule_rows()
    if not rows:
        return "Kun tartibi bo'sh. /qosh 07:00 Nonushta"
    return "📋 Kun tartibi:\n" + "\n".join(f"{i}. {r['time']} — {r['text']}" for i, r in enumerate(rows, 1))


def notes_text(day: str):
    with db() as con:
        rows = con.execute("SELECT time, text FROM notes WHERE day=? ORDER BY id", (day,)).fetchall()
    if not rows:
        return f"{day}: qaydlar yo'q."
    return f"📝 {day}:\n" + "\n".join(f"• {r['time']} {r['text']}" for r in rows)


# ---------- Eslatmalar ----------
async def send_reminder(context: ContextTypes.DEFAULT_TYPE):
    chat = owner_chat()
    if chat:
        await context.bot.send_message(chat, f"⏰ {context.job.data}")


async def morning_brief(context: ContextTypes.DEFAULT_TYPE):
    chat = owner_chat()
    if not chat:
        return
    text = f"☀️ Xayrli tong! Bugun {DAYS[day_index()]}.\n\n{schedule_text()}\n\n{meal_text()}\n\n{exercise_text('ertalab')}"
    await context.bot.send_message(chat, text)
    if get_setting("mom_on", "1") == "1":
        await context.bot.send_message(chat, meal_text(mom=True) + "\n\n" + exercise_text("ona"))


async def evening_brief(context: ContextTypes.DEFAULT_TYPE):
    chat = owner_chat()
    if not chat:
        return
    await context.bot.send_message(
        chat,
        f"🌙 Kun yakuni.\n{exercise_text('kechqurun')}\n\n"
        "Bugungi kun haqida qayd yozing: nima qildingiz, nima yedingiz, o'zingizni qanday his qildingiz?\n"
        "Shunchaki xabar yuboring — qayd sifatida saqlanadi.\n\n" + notes_text(now().strftime("%Y-%m-%d")),
    )


def reschedule(app: Application):
    jq = app.job_queue
    for job in jq.jobs():
        job.schedule_removal()
    for r in schedule_rows():
        h, m = map(int, r["time"].split(":"))
        jq.run_daily(send_reminder, dt.time(h, m, tzinfo=TZ), data=r["text"], name=f"s{r['id']}")
    mh, mm = map(int, get_setting("morning", "06:35").split(":"))
    eh, em = map(int, get_setting("evening", "21:45").split(":"))
    jq.run_daily(morning_brief, dt.time(mh, mm, tzinfo=TZ), name="morning")
    jq.run_daily(evening_brief, dt.time(eh, em, tzinfo=TZ), name="evening")
    log.info("Rejalashtirilgan ishlar: %d", len(jq.jobs()))


# ---------- Buyruqlar ----------
HELP = """Buyruqlar:
/bugun — bugungi reja, ratsion, mashq
/reja — kun tartibi
/qosh 07:00 matn — rejaga band qo'shish (har kuni eslatiladi)
/ochir 3 — 3-bandni o'chirish
/ovqat — bugungi ratsion
/mashq — ertalab/kechki mashq
/ona — onam uchun ratsion va mashq
/qayd matn — qayd yozish (yoki shunchaki xabar yuboring)
/qaydlar — bugungi qaydlar
/hafta — oxirgi 7 kun qaydlari
/vazn 82.5 — vaznni yozish
/ona_vazn 90 — onamning vaznini yozish
/vaznlar — vazn tarixi
/vaqt 06:30 21:45 — ertalabki va kechki xabar vaqtlari
/ona_ochir, /ona_yoq — onam rejasini o'chirish/yoqish
Dori nomini shunchaki yozing (masalan: nimesil) yoki /dori nomi — uyda bunday dori bormi, nima uchun, alternativi (masalan: /dori nimesil, /dori og'riq)
/dorilar — uydagi barcha dorilar ro'yxati
/savol matn — AI'ga savol
/guruh — (guruhda yozing) shu guruhni oilaviy guruh qilish"""


MEMBER_HELP = """Salom! Men oilaviy yordamchiman. Quyidagilarni so'rang:
• Dori nomini yozing (masalan: nimesil) — uyda bormi, nima uchun, alternativi
• /ovqat — bugungi ratsion, /mashq — mashqlar, /ona — onam rejasi
• /savol matn yoki guruhda savolni "?" bilan tugating yoki meni @ bilan chaqiring"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not OWNER_ID and not get_setting("owner_user"):
        set_setting("owner_user", update.effective_user.id)
    if not is_owner(update):
        if await is_member(update, context):
            await update.message.reply_text(MEMBER_HELP)
        else:
            await update.message.reply_text("Bu oilaviy bot.")
        return
    if update.effective_chat.type != "private":
        return
    set_setting("owner_chat", update.effective_chat.id)
    reschedule(context.application)
    await update.message.reply_text("Salom! Men sizning shaxsiy yordamchingizman.\n\n" + HELP)


def family_chat():
    v = get_setting("family_chat")
    return int(v) if v else None


async def is_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    """Egasi yoki oilaviy guruh a'zosi (guruhda yoki shaxsiy yozishmada)."""
    if is_owner(update):
        return True
    fam = family_chat()
    if not fam:
        return False
    if update.effective_chat.id == fam:
        return True
    if update.effective_chat.type == "private":
        try:
            m = await context.bot.get_chat_member(fam, update.effective_user.id)
            return m.status in ("member", "administrator", "creator", "restricted")
        except Exception:  # noqa: BLE001
            return False
    return False


def member_ok(fn):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await is_member(update, context):
            return
        await fn(update, context)

    return wrapper


def owner_only(fn):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not is_owner(update):
            return
        await fn(update, context)

    return wrapper


@owner_only
async def help_cmd(update, context):
    await update.message.reply_text(HELP)


@owner_only
async def today(update, context):
    await update.message.reply_text(f"{schedule_text()}\n\n{meal_text()}")
    kind = "ertalab" if now().hour < 14 else "kechqurun"
    await update.message.reply_text(exercise_text(kind))


@owner_only
async def reja(update, context):
    await update.message.reply_text(schedule_text())


@owner_only
async def qosh(update, context):
    try:
        t = context.args[0]
        dt.datetime.strptime(t, "%H:%M")
        text = " ".join(context.args[1:]).strip()
        assert text
    except Exception:
        await update.message.reply_text("Namuna: /qosh 07:00 Nonushta")
        return
    with db() as con:
        con.execute("INSERT INTO schedule(time, text) VALUES(?, ?)", (t.zfill(5), text))
    reschedule(context.application)
    await update.message.reply_text("Qo'shildi.\n\n" + schedule_text())


@owner_only
async def ochir(update, context):
    rows = schedule_rows()
    try:
        r = rows[int(context.args[0]) - 1]
    except Exception:
        await update.message.reply_text("Namuna: /ochir 3")
        return
    with db() as con:
        con.execute("DELETE FROM schedule WHERE id=?", (r["id"],))
    reschedule(context.application)
    await update.message.reply_text("O'chirildi.\n\n" + schedule_text())


@member_ok
async def ovqat(update, context):
    await update.message.reply_text(meal_text())


@member_ok
async def mashq(update, context):
    await update.message.reply_text(exercise_text("ertalab") + "\n\n" + exercise_text("kechqurun"))


@member_ok
async def ona(update, context):
    await update.message.reply_text(meal_text(mom=True) + "\n\n" + exercise_text("ona"))


def save_note(text):
    n = now()
    with db() as con:
        con.execute("INSERT INTO notes(day, time, text) VALUES(?, ?, ?)", (n.strftime("%Y-%m-%d"), n.strftime("%H:%M"), text))


@owner_only
async def qayd(update, context):
    text = " ".join(context.args).strip()
    if not text:
        await update.message.reply_text("Namuna: /qayd Bugun 8000 qadam yurdim")
        return
    save_note(text)
    await update.message.reply_text("✅ Saqlandi.")


QWORDS = {"nima", "nega", "nimaga", "qanday", "qaysi", "qachon", "qayerda", "qayerga", "kim", "necha", "qancha", "qanaqa", "bormi", "mumkinmi", "aytib", "tushuntir", "maslahat", "yordam", "что", "как", "почему"}


async def ai_reply(update: Update, text: str):
    if not ai.enabled():
        await update.message.reply_text("Bu savolga hozir javob bera olmayman (AI ulanmagan).")
        return
    ctx = ""
    rt = update.message.reply_to_message
    if rt and (rt.text or rt.caption):
        ctx = (rt.text or rt.caption)[:500]
    try:
        await update.get_bot().send_chat_action(update.effective_chat.id, "typing")
        out = await ai.ask(text, ctx)
    except Exception:  # noqa: BLE001
        log.exception("AI xato")
        await update.message.reply_text("Hozir javob bera olmadim, birozdan keyin qayta urinib ko'ring.")
        return
    await update.message.reply_text(out[:4000] or "Javob topilmadi.")


@member_ok
async def savol(update, context):
    q = " ".join(context.args).strip()
    if not q:
        await update.message.reply_text("Namuna: /savol Kechqurun nima yesam yaxshi?")
        return
    await ai_reply(update, q)


async def text_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    text = (msg.text or "").strip()
    if not text:
        return
    chat = update.effective_chat
    bot_name = (context.bot.username or "").lower()
    log.info("xabar: chat=%s turi=%s egasi=%s", chat.id, chat.type, is_owner(update))
    if chat.type in ("group", "supergroup"):
        if chat.id != family_chat():
            return
        mentioned = bool(bot_name) and f"@{bot_name}" in text.lower()
        replied = bool(msg.reply_to_message and msg.reply_to_message.from_user
                       and msg.reply_to_message.from_user.id == context.bot.id)
        if not (mentioned or replied or text.endswith("?")):
            return
        if bot_name:
            text = re.sub(f"@{bot_name}", "", text, flags=re.I).strip()
        med = med_lookup(text.rstrip("?").strip())
        if med:
            await msg.reply_text(med[:4000])
        else:
            await ai_reply(update, text)
        return
    # shaxsiy yozishma
    if is_owner(update):
        low = text.lower()
        if low.startswith("qayd"):  # aniq qayd: "qayd: bugun ..." yoki "qayd bugun ..."
            body = re.sub(r"^qayd\w*[:\-\s]*", "", text, flags=re.I).strip()
            if body:
                save_note(body)
                await msg.reply_text("✅ Qayd saqlandi.")
                return
        med = med_lookup(text.rstrip("?").strip())
        if med:  # dori nomiga o'xshasa
            await msg.reply_text(med[:4000])
            return
        question = text.endswith("?") or low.split()[0] in QWORDS
        if not question and ai.enabled():
            try:
                question = await ai.is_question(text)
            except Exception:  # noqa: BLE001
                question = False
        if question:
            await ai_reply(update, text)
            return
        save_note(text)
        await msg.reply_text("✅ Qayd saqlandi. (Savol bo'lsa — oxiriga ? qo'ying.)")
    elif await is_member(update, context):
        med = med_lookup(text)
        if med:
            await msg.reply_text(med[:4000])
        else:
            await ai_reply(update, text)


async def media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Oilaviy guruhdagi rasm/video/hujjatlarni Google Drive'ga saqlash."""
    msg = update.message
    if not msg or update.effective_chat.id != family_chat() or not drive.enabled():
        return
    if msg.photo:
        f, ext, mime, kind = msg.photo[-1], "jpg", "image/jpeg", "Rasmlar"
    elif msg.video:
        f, ext, mime, kind = msg.video, "mp4", msg.video.mime_type or "video/mp4", "Videolar"
    elif msg.video_note:
        f, ext, mime, kind = msg.video_note, "mp4", "video/mp4", "Videolar"
    elif msg.document:
        f = msg.document
        ext = (f.file_name or "file").rsplit(".", 1)[-1] if "." in (f.file_name or "") else "bin"
        mime, kind = f.mime_type or "application/octet-stream", "Hujjatlar"
    else:
        return
    size = getattr(f, "file_size", 0) or 0
    big = size > 20 * 1024 * 1024
    if big and not bigfile.enabled():
        await msg.reply_text("⚠️ Fayl 20 MB dan katta, saqlab bo'lmadi.")
        return
    if size > 1900 * 1024 * 1024:
        await msg.reply_text("⚠️ Fayl 2 GB dan katta, saqlab bo'lmadi.")
        return
    who = (msg.from_user.first_name if msg.from_user else "noma'lum").replace("/", "-")
    stamp = msg.date.astimezone(TZ).strftime("%Y-%m-%d_%H-%M-%S")
    name = f"{stamp}_{who}.{ext}"
    sub = f"{kind}/{msg.date.astimezone(TZ).strftime('%Y-%m')}"
    tmpdir = os.path.dirname(DB_PATH) or "."
    path = f"{tmpdir}/tmp_{f.file_unique_id}.{ext}"
    try:
        if big:
            await msg.reply_text("⏳ Katta fayl, yuklanmoqda...")
            got = await bigfile.download(msg.chat_id, msg.message_id, f"{tmpdir}/tmp_big")
            if not got:
                raise RuntimeError("katta fayl yuklanmadi")
            path = got
        else:
            tg = await context.bot.get_file(f.file_id)
            await tg.download_to_drive(path)
        await drive.upload(path, name, mime, sub)
        await msg.set_reaction("👍")
    except Exception:  # noqa: BLE001
        log.exception("Drive yuklash xatosi")
        await msg.reply_text("⚠️ Faylni Google Drive'ga saqlab bo'lmadi.")
    finally:
        if os.path.exists(path):
            os.remove(path)


@owner_only
async def guruh(update, context):
    if update.effective_chat.type not in ("group", "supergroup"):
        await update.message.reply_text("Bu buyruqni oilaviy guruhning o'zida yozing.")
        return
    set_setting("family_chat", update.effective_chat.id)
    await update.message.reply_text(
        "✅ Oilaviy guruh sifatida saqlandi. Endi guruh a'zolari dori, ovqat, mashq va savollar uchun foydalana oladi. "
        "Savolni '?' bilan tugating yoki meni @ bilan chaqiring. Qaydlar va vazn faqat egasida qoladi."
    )


@owner_only
async def qaydlar(update, context):
    await update.message.reply_text(notes_text(now().strftime("%Y-%m-%d")))


@owner_only
async def hafta(update, context):
    parts = [notes_text((now() - dt.timedelta(days=i)).strftime("%Y-%m-%d")) for i in range(6, -1, -1)]
    await update.message.reply_text("\n\n".join(parts)[:4000])


async def _weight(update, context, who):
    try:
        w = float(context.args[0].replace(",", "."))
    except Exception:
        await update.message.reply_text("Namuna: /vazn 82.5")
        return
    save_note(f"[vazn:{who}] {w}")
    await update.message.reply_text(f"⚖️ {who}: {w} kg yozildi.")


@owner_only
async def vazn(update, context):
    await _weight(update, context, "men")


@owner_only
async def ona_vazn(update, context):
    await _weight(update, context, "onam")


@owner_only
async def vaznlar(update, context):
    with db() as con:
        rows = con.execute("SELECT day, text FROM notes WHERE text LIKE '[vazn:%' ORDER BY id DESC LIMIT 30").fetchall()
    if not rows:
        await update.message.reply_text("Hali vazn yozilmagan. /vazn 82.5")
        return
    await update.message.reply_text("⚖️ Vazn tarixi:\n" + "\n".join(f"{r['day']} {r['text']}" for r in reversed(rows)))


@owner_only
async def vaqt(update, context):
    try:
        m, e = context.args[0], context.args[1]
        dt.datetime.strptime(m, "%H:%M"), dt.datetime.strptime(e, "%H:%M")
    except Exception:
        await update.message.reply_text("Namuna: /vaqt 06:30 21:45")
        return
    set_setting("morning", m)
    set_setting("evening", e)
    reschedule(context.application)
    await update.message.reply_text(f"Ertalabki xabar {m}, kechki xabar {e} da keladi.")


@owner_only
async def ona_ochir(update, context):
    set_setting("mom_on", "0")
    await update.message.reply_text("Onam rejasi ertalabki xabardan olib tashlandi.")


@owner_only
async def ona_yoq(update, context):
    set_setting("mom_on", "1")
    await update.message.reply_text("Onam rejasi ertalabki xabarga qo'shildi.")


@member_ok
async def dori(update, context):
    q = " ".join(context.args).strip()
    if not q:
        await update.message.reply_text("Namuna: /dori nimesil yoki /dori ibuprofen yoki /dori og'riq")
        return
    await update.message.reply_text(med_answer(q)[:4000])


@member_ok
async def dorilar(update, context):
    lines = [f"{i}. {m[0]}" for i, m in enumerate(MEDS, 1)]
    text = f"💊 Uydagi dorilar ({len(MEDS)} ta):\n" + "\n".join(lines)
    for i in range(0, len(text), 3800):
        await update.message.reply_text(text[i:i + 3800])
    await update.message.reply_text(NOTES)


async def post_init(app: Application):
    reschedule(app)


def main():
    init_db()
    app = Application.builder().token(TOKEN).post_init(post_init).concurrent_updates(True).build()
    cmds = {
        "start": start, "help": help_cmd, "bugun": today, "reja": reja, "qosh": qosh, "ochir": ochir,
        "ovqat": ovqat, "mashq": mashq, "ona": ona, "qayd": qayd, "qaydlar": qaydlar, "hafta": hafta,
        "vazn": vazn, "ona_vazn": ona_vazn, "vaznlar": vaznlar, "vaqt": vaqt,
        "dori": dori, "savol": savol, "guruh": guruh, "dorilar": dorilar, "ona_ochir": ona_ochir, "ona_yoq": ona_yoq,
    }
    for name, fn in cmds.items():
        app.add_handler(CommandHandler(name, fn))
    app.add_handler(MessageHandler(filters.PHOTO | filters.VIDEO | filters.VIDEO_NOTE | filters.Document.ALL, media))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_router))
    app.run_polling()


if __name__ == "__main__":
    main()
