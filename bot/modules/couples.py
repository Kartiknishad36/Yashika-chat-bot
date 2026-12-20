import random
from datetime import date
from pyrogram import filters
from pyrogram.types import Message
from pyrogram.enums import ChatMembersFilter

from bot import bot, LOGGER

_daily_couples: dict = {}


@bot.on_message(filters.command(["shipping", "couples", "couple"]) & filters.group)
async def couples_cmd(_, message: Message):
    chat_id = message.chat.id
    today = str(date.today())

    cached = _daily_couples.get(chat_id)
    if cached and cached[0] == today:
        return await message.reply_text(cached[1])

    try:
        members = []
        async for m in bot.get_chat_members(chat_id, filter=ChatMembersFilter.SEARCH):
            if m.user and not m.user.is_bot and not m.user.is_deleted:
                members.append(m.user)
            if len(members) >= 50:
                break
    except Exception as e:
        LOGGER.error(f"couples members error: {e}")
        return await message.reply_text(
            "Couldn't fetch members. Make sure I am admin with permission to see members."
        )

    if len(members) < 2:
        return await message.reply_text("Need at least 2 members in the group.")

    a, b = random.sample(members, 2)
    text = (
        f"💕 <b>Couple of the Day</b> 💕\n\n"
        f"{a.mention} + {b.mention} = ❤️\n\n"
        f"<i>{date.today().strftime('%d %B %Y')}</i>"
    )
    _daily_couples[chat_id] = (today, text)
    await message.reply_text(text)
