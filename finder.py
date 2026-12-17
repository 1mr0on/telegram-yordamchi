"""Dori qidirish: nomi yoki faol modda bo'yicha (lotin/kirill, xatolarga chidamli)."""
import difflib
import re

from medicines import GROUPS, MEDS, NOTES

_CYR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщыэюя", "a b v g d e e j z i y k l m n o p r s t u f h s ch sh sh i e yu ya".split()))


def norm(s: str) -> str:
    s = s.lower().replace("’", "").replace("'", "").replace("ʻ", "").replace("`", "")
    s = "".join(_CYR.get(c, "" if c in "ьъ" else c) for c in s)
    s = s.replace("zh", "j").replace("ts", "s").replace("ph", "f").replace("ck", "k").replace("th", "t")
    s = re.sub(r"c(?=[eiy])", "s", s).replace("c", "k").replace("w", "v").replace("q", "k").replace("x", "ks")
    s = re.sub(r"[^a-z0-9]", "", s)
    return re.sub(r"(.)\1+", r"\1", s)


def _base_name(name: str) -> str:
    return re.sub(r"\(.*?\)|\d+[\d,.]*\s*(мг|мкг|мл|г|ме|%).*", "", name, flags=re.I)


INDEX = []
for m in MEDS:
    INDEX.append({"m": m, "name": norm(_base_name(m[0])), "full": norm(m[0]), "inn": norm(m[1])})


def search(q: str):
    """Qaytaradi (aniq_mos, o'xshash_nomlar, modda_bo'yicha)."""
    nq = norm(q)
    if len(nq) < 3:
        return [], [], []
    exact = [e["m"] for e in INDEX if nq == e["name"] or nq == e["full"] or (len(nq) >= 4 and (nq in e["name"] or e["name"] in nq))]
    by_inn = [e["m"] for e in INDEX if nq in e["inn"] and e["m"] not in exact]
    similar = []
    if not exact:
        scored = sorted(((difflib.SequenceMatcher(None, nq, e["name"]).ratio(), e["m"]) for e in INDEX), key=lambda x: -x[0])
        exact = [m for r, m in scored[:1] if r >= 0.8]
        similar = [m for r, m in scored if 0.6 <= r < 0.8 and m not in exact][:3]
    return exact, similar, by_inn


def group_hits(q: str):
    nq = norm(q)
    out = []
    for key, (title, kw) in GROUPS.items():
        if any(len(w) >= 3 and (nq in norm(w) or norm(w) in nq) for w in kw.split()) or nq in norm(title):
            out.append(key)
    return out


def card(m) -> str:
    return f"💊 {m[0]}\nModda: {m[1]}\nNima uchun: {m[3]}\nCheklov: {m[4]}"


def alternatives(m):
    same = [x for x in MEDS if x is not m and x[1] == m[1] or (x is not m and norm(m[1]) == norm(x[1]))]
    group = [x for x in MEDS if x[2] == m[2] and x is not m and x not in same]
    return same, group


def answer(q: str) -> str:
    exact, similar, by_inn = search(q)
    if exact:
        parts = []
        for m in exact[:3]:
            same, group = alternatives(m)
            t = card(m)
            if same:
                t += "\n🔁 Shu moddali boshqa dorilar uyda: " + ", ".join(x[0] for x in same)
            elif group:
                t += "\n🔁 Shu guruhdagi (" + GROUPS[m[2]][0] + ") uydagi dorilar: " + ", ".join(x[0] for x in group[:8])
            parts.append(t)
        return "✅ Uyda bor:\n\n" + "\n\n".join(parts) + "\n\n" + FOOT
    if by_inn:
        return "✅ Shu modda quyidagi dorilarda bor:\n" + "\n".join(f"• {m[0]} — {m[3]}" for m in by_inn[:10]) + "\n\n" + FOOT
    keys = group_hits(q)
    if keys:
        return "\n\n".join(
            f"📂 {GROUPS[k][0]}:\n" + "\n".join(f"• {m[0]}" for m in MEDS if m[2] == k) for k in keys[:2]
        ) + "\n\nBatafsil: /dori nomi\n\n" + FOOT
    msg = "❌ Bunday dori uyda yo'q."
    if similar:
        msg += "\nBalki shulardan birini nazarda tutdingiz: " + ", ".join(m[0] for m in similar)
    msg += "\nAlternativ kerak bo'lsa, dori nima uchun kerakligini yozing (masalan: /dori og'riq, /dori allergiya) — uyda borlarini ko'rsataman. Uyda yo'q dori uchun almashtirishni dorixonachi/shifokor bilan kelishing."
    return msg


FOOT = "⚠️ Doza va almashtirishni shifokor yoki dorixonachi bilan kelishing."


def lookup(q: str):
    """Oddiy xabar uchun: dori topilsa javob matni, aks holda None."""
    if len(q.split()) > 3:
        return None
    exact, _similar, by_inn = search(q)
    if exact or by_inn or group_hits(q):
        return answer(q)
    return None
