"""20 MB dan katta fayllarni MTProto (Telethon) orqali yuklab olish (2 GB gacha)."""
import os

API_ID = int(os.environ.get("TG_API_ID", "0") or 0)
API_HASH = os.environ.get("TG_API_HASH", "")
SESSION = os.environ.get("TG_SESSION", "/data/tl_bot")
_client = None


def enabled() -> bool:
    return bool(API_ID and API_HASH)


async def download(chat_id: int, message_id: int, dest_dir: str) -> str | None:
    """Xabardagi faylni dest_dir ga yuklaydi, fayl yo'lini qaytaradi."""
    global _client
    from telethon import TelegramClient

    if _client is None:
        _client = TelegramClient(SESSION, API_ID, API_HASH)
        await _client.start(bot_token=os.environ["BOT_TOKEN"])
    msg = await _client.get_messages(chat_id, ids=message_id)
    if not msg or not msg.media:
        return None
    os.makedirs(dest_dir, exist_ok=True)
    return await _client.download_media(msg, file=dest_dir + "/")
