import random
from datetime import datetime, timedelta
from pyrogram import filters
from pyrogram.types import Message
from pyrogram.enums import ChatAction
from pyrogram.errors import MessageEmpty, FloodWait
from deep_translator import GoogleTranslator

from bot import bot, LOGGER
from bot.database import (
    get_random_reply, save_reply, get_chat_lang, set_chat_lang,
    get_chatbot_status, set_chatbot_status, is_banned,
    add_served_user, add_served_chat,
)

# Simple anti-spam
_spam_count: dict = {}
_blocklist: dict = {}


def _check_spam(user_id: int) -> bool:
    """Returns True if user is currently blocked for spam."""
    now = datetime.now()
    expired = [uid for uid, t in _blocklist.items() if t <= now]
    for uid in expired:
        _blocklist.pop(uid, None)

    if user_id in _blocklist:
        return True

    data = _spam_count.get(user_id)
    if not data:
        _spam_count[user_id] = {"count": 1, "last": now}
        return False

    if (now - data["last"]).total_seconds() <= 3:
        data["count"] += 1
    else:
        data["count"] = 1
    data["last"] = now

    if data["count"] >= 6:
        _blocklist[user_id] = now + timedelta(minutes=1)
        _spam_count.pop(user_id, None)
        return True
    return False


@bot.on_message(filters.command("chatbot") & filters.group)
async def chatbot_toggle(_, message: Message):
    if len(message.command) < 2:
        status = await get_chatbot_status(message.chat.id)
        return await message.reply_text(
            f"Chatbot is currently <b>{status}</b>.\n"
            "Usage: <code>/chatbot on</code> or <code>/chatbot off</code>"
        )
    arg = message.command[1].lower()
    if arg in ("on", "enable", "yes"):
        await set_chatbot_status(message.chat.id, "enabled")
        await message.reply_text("✅ Chatbot <b>enabled</b> in this chat.")
    elif arg in ("off", "disable", "no"):
        await set_chatbot_status(message.chat.id, "disabled")
        await message.reply_text("❌ Chatbot <b>disabled</b> in this chat.")
    else:
        await message.reply_text("Use <code>/chatbot on</code> or <code>/chatbot off</code>")


@bot.on_message(filters.command("lang"))
async def set_lang(_, message: Message):
    if len(message.command) < 2:
        current = await get_chat_lang(message.chat.id)
        return await message.reply_text(
            f"Current language: <b>{current}</b>\n"
            "Example: <code>/lang hi</code> (Hindi), <code>/lang en</code> (English)"
        )
    code = message.command[1].lower()
    await set_chat_lang(message.chat.id, code)
    await message.reply_text(f"✅ Chat language set to <b>{code}</b>")


@bot.on_message(
    filters.incoming
    & ~filters.bot
    & ~filters.via_bot
    & ~filters.service
)
async def auto_chatbot(_, message: Message):
    try:
        if not message.from_user:
            return
        user_id = message.from_user.id
        chat_id = message.chat.id

        if await is_banned(user_id):
            return

        if _check_spam(user_id):
            try:
                await message.reply_text(
                    f"{message.from_user.mention}, you are blocked for 1 minute due to spam."
                )
            except Exception:
                pass
            return

        if message.chat.type.name in ("GROUP", "SUPERGROUP"):
            await add_served_chat(chat_id)
        else:
            await add_served_user(user_id)

        if message.text and message.text.startswith(("/", "!", ".", "?", "#")):
            return

        status = await get_chatbot_status(chat_id)
        if status == "disabled":
            return

        is_private = message.chat.type.name == "PRIVATE"
        is_reply_to_bot = (
            message.reply_to_message
            and message.reply_to_message.from_user
            and message.reply_to_message.from_user.id == bot.id
        )
        is_mention = bool(
            message.text
            and bot.username
            and f"@{bot.username}".lower() in message.text.lower()
        )

        should_reply = is_private or is_reply_to_bot or is_mention
        if not should_reply:
            if message.reply_to_message and message.text:
                await save_reply(
                    message.reply_to_message.text or "",
                    message.text,
                    "none",
                )
            return

        if message.reply_to_message and message.reply_to_message.from_user:
            if message.reply_to_message.from_user.id != bot.id and message.text:
                await save_reply(
                    message.reply_to_message.text or str(message.reply_to_message.id),
                    message.text,
                    "none",
                )

        word = message.text or ""
        reply_data = await get_random_reply(word)

        if not reply_data:
            if is_private or is_reply_to_bot:
                await message.reply_text("I don't understand that yet. Teach me by replying!")
            return

        response = reply_data.get("text")
        check = reply_data.get("check", "none")

        lang = await get_chat_lang(chat_id)
        if check == "none" and response and lang and lang not in ("en", "nolang", "none"):
            try:
                response = GoogleTranslator(source="auto", target=lang).translate(str(response))
            except Exception:
                pass

        await bot.send_chat_action(chat_id, ChatAction.TYPING)

        try:
            if check == "sticker":
                await message.reply_sticker(response)
            elif check == "photo":
                await message.reply_photo(response)
            elif check == "video":
                await message.reply_video(response)
            elif check in ("animation", "gif"):
                await message.reply_animation(response)
            elif check == "voice":
                await message.reply_voice(response)
            elif check == "audio":
                await message.reply_audio(response)
            else:
                await message.reply_text(str(response))
        except MessageEmpty:
            await message.reply_text("🤔")
        except FloodWait as e:
            LOGGER.warning(f"FloodWait {e.value}s")
        except Exception as e:
            LOGGER.error(f"Reply error: {e}")

        if is_reply_to_bot and message.text:
            original = message.reply_to_message.text or ""
            await save_reply(original, message.text, "none")

    except Exception as e:
        LOGGER.error(f"chatbot handler: {e}")
