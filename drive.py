"""Google Drive'ga yuklash (OAuth refresh token orqali, faqat bot yaratgan papka/fayllar)."""
import os
import time

import httpx

CID = os.environ.get("GOOGLE_CLIENT_ID", "")
SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "")
RTOKEN = os.environ.get("GOOGLE_REFRESH_TOKEN", "")
ROOT_NAME = os.environ.get("DRIVE_FOLDER", "Oilaviy guruh")

_tok = {"v": "", "exp": 0.0}
_folders: dict[str, str] = {}


def enabled() -> bool:
    return bool(CID and SECRET and RTOKEN)


async def _token(c: httpx.AsyncClient) -> str:
    if _tok["v"] and time.time() < _tok["exp"] - 60:
        return _tok["v"]
    r = await c.post("https://oauth2.googleapis.com/token", data={
        "client_id": CID, "client_secret": SECRET, "refresh_token": RTOKEN, "grant_type": "refresh_token"})
    r.raise_for_status()
    j = r.json()
    _tok["v"], _tok["exp"] = j["access_token"], time.time() + j.get("expires_in", 3000)
    return _tok["v"]


async def _folder(c, h, name: str, parent: str | None, saved: dict) -> str:
    key = f"{parent}/{name}"
    if key in _folders:
        return _folders[key]
    q = f"name='{name}' and mimeType='application/vnd.google-apps.folder' and trashed=false"
    if parent:
        q += f" and '{parent}' in parents"
    r = await c.get("https://www.googleapis.com/drive/v3/files", headers=h, params={"q": q, "fields": "files(id)"})
    r.raise_for_status()
    files = r.json().get("files", [])
    if files:
        fid = files[0]["id"]
    else:
        meta = {"name": name, "mimeType": "application/vnd.google-apps.folder"}
        if parent:
            meta["parents"] = [parent]
        r = await c.post("https://www.googleapis.com/drive/v3/files", headers=h, json=meta)
        r.raise_for_status()
        fid = r.json()["id"]
    _folders[key] = fid
    return fid


async def upload(path: str, filename: str, mime: str, sub: str) -> str:
    """Faylni 'Oilaviy guruh/<sub>/' papkasiga yuklaydi, havolani qaytaradi."""
    async with httpx.AsyncClient(timeout=600) as c:
        h = {"Authorization": f"Bearer {await _token(c)}"}
        root = await _folder(c, h, ROOT_NAME, None, {})
        parent = root
        for part in sub.split("/"):  # masalan "Rasmlar/2026-12"
            parent = await _folder(c, h, part, parent, {})
        size = os.path.getsize(path)
        r = await c.post(
            "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&fields=id,webViewLink",
            headers={**h, "X-Upload-Content-Type": mime, "X-Upload-Content-Length": str(size)},
            json={"name": filename, "parents": [parent]},
        )
        r.raise_for_status()
        url = r.headers["Location"]
        async def chunks():
            with open(path, "rb") as f:
                while block := f.read(8 * 1024 * 1024):
                    yield block

        r = await c.put(url, headers={"Content-Length": str(size), "Content-Type": mime}, content=chunks())
        r.raise_for_status()
        return r.json().get("webViewLink", "")
