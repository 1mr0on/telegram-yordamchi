"""Savollarga javob beruvchi AI (Gemini yoki Claude). Provayder AI_PROVIDER o'zgaruvchisi bilan almashtiriladi."""
import logging
import os

import httpx

from medicines import MEDS

log = logging.getLogger("ai")
PROVIDER = os.environ.get("AI_PROVIDER", "gemini").lower()
GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_MODELS = [m for m in (os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite"), "gemini-3.1-flash-lite", "gemini-3.5-flash") if m]
CLAUDE_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")


def enabled() -> bool:
    return bool(GEMINI_KEY if PROVIDER == "gemini" else CLAUDE_KEY)


def system_prompt() -> str:
    meds = "; ".join(f"{m[0]} ({m[1]}: {m[3]})" for m in MEDS)
    return (
        "Sen oilaviy Telegram guruhidagi yordamchisan. O'zbek tilida (lotin yozuvida), qisqa va aniq javob ber, "
        "ortiqcha gapirma, bilmasang 'bilmayman' de, o'zingdan to'qima. Mavzular: kun tartibi, ovqatlanish, "
        "yengil mashqlar, sog'lom turmush, uy ro'zg'ori va umumiy savollar.\n"
        "Sog'liq savollarida: tashxis qo'yma, dorini faqat uydagi ro'yxatdan va yo'riqnomadagi dozada eslat, "
        "homilador/emizikli/bolalar uchun cheklovlarni ayt, og'ir yoki davom etayotgan belgilarda shifokorga "
        "murojaat qilishni tavsiya qil (xavfli belgilarda tez yordam 103).\n"
        f"Uydagi dorilar ro'yxati: {meds}"
    )


async def ask(question: str, context: str = "", system: str = "", max_tokens: int = 1500, models=None) -> str:
    prompt = question if not context else f"(Oldingi xabar: {context})\n\nSavol: {question}"
    system = system or system_prompt()
    async with httpx.AsyncClient(timeout=20) as c:
        if PROVIDER == "claude":
            r = await c.post(
                "https://api.anthropic.com/v1/messages",
                headers={"x-api-key": CLAUDE_KEY, "anthropic-version": "2023-06-01"},
                json={"model": CLAUDE_MODEL, "max_tokens": min(max_tokens, 800), "system": system,
                      "messages": [{"role": "user", "content": prompt}]},
            )
            r.raise_for_status()
            return r.json()["content"][0]["text"].strip()
        body = {
            "systemInstruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": max_tokens},
        }
        last = None
        for model in (models or GEMINI_MODELS):  # band/yo'q modelda keyingisiga o'tamiz
            try:
                r = await c.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                    headers={"x-goog-api-key": GEMINI_KEY}, json=body,
                )
                r.raise_for_status()
                parts = r.json()["candidates"][0]["content"]["parts"]
                return "".join(p.get("text", "") for p in parts).strip()
            except Exception as e:  # noqa: BLE001
                last = e
                log.warning("Gemini %s xato: %s", model, type(e).__name__)
        raise last


CLASSIFY_SYSTEM = (
    "Foydalanuvchi o'z shaxsiy botiga xabar yozdi. Xabar turini aniqla va FAQAT bitta so'z yoz: "
    "NOTE — agar bu o'zi haqidagi kundalik yozuv bo'lsa (nima qildi, nima yedi, qanday his qildi, o'lchov, vazn, qadam); "
    "QUESTION — agar savol, so'rov, maslahat yoki ma'lumot talab qilsa."
)


async def is_question(text: str) -> bool:
    out = await ask(text, system=CLASSIFY_SYSTEM, max_tokens=20, models=["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"])
    return "QUESTION" in out.upper()
