import time
from pyrogram import filters
from pyrogram.types import Message

from bot import bot, get_readable_time
from bot.database import set_afk, remove_afk, get_afk


@bot.on_message(filters.command("afk"))
async def afk_cmd(_, message: Message):
    reason = ""
    if len(message.command) > 1:
        reason = message.text.split(None, 1)[1]
    await set_afk(message.from_user.id, reason)
    text = f"{message.from_user.mention} is now <b>AFK</b>."
    if reason:
        text += f"\nReason: {reason}"
    await message.reply_text(text)


@bot.on_message(filters.group & filters.incoming & ~filters.bot, group=8)
async def afk_watcher(_, message: Message):
    if not message.from_user:
        return

    afk_data = await get_afk(message.from_user.id)
    if afk_data:
        await remove_afk(message.from_user.id)
        gone = get_readable_time(int(time.time() - afk_data.get("time", time.time())))
        await message.reply_text(
            f"Welcome back {message.from_user.mention}!\nYou were AFK for <code>{gone}</code>."
        )

    check_ids = set()
    if message.reply_to_message and message.reply_to_message.from_user:
        check_ids.add(message.reply_to_message.from_user.id)
    if message.entities:
        for ent in message.entities:
            if ent.user:
                check_ids.add(ent.user.id)

    for uid in check_ids:
        if uid == message.from_user.id:
            continue
        data = await get_afk(uid)
        if data:
            gone = get_readable_time(int(time.time() - data.get("time", time.time())))
            reason = data.get("reason") or "No reason"
            try:
                user = await bot.get_users(uid)
                name = user.mention
            except Exception:
                name = f"<code>{uid}</code>"
            await message.reply_text(
                f"{name} is <b>AFK</b> since <code>{gone}</code>.\nReason: {reason}"
            )
