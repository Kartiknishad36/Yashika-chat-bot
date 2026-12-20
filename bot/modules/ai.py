from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message

from bot import bot
from bot.helpers.ai import ask_gemini, ask_blackbox


async def _get_query(message: Message) -> str | None:
    if message.reply_to_message and message.reply_to_message.text:
        if len(message.command) == 1:
            return message.reply_to_message.text
    if len(message.command) > 1:
        return message.text.split(None, 1)[1]
    return None


@bot.on_message(filters.command(["ai", "chatgpt", "ask"]))
async def ai_cmd(_, message: Message):
    query = await _get_query(message)
    if not query:
        return await message.reply_text(
            "Example:\n<code>/ai What is Python?</code>"
        )
    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    result = await ask_gemini(query)
    await message.reply_text(result, quote=True)


@bot.on_message(filters.command(["gemini", "bard"]))
async def gemini_cmd(_, message: Message):
    query = await _get_query(message)
    if not query:
        return await message.reply_text(
            "Example:\n<code>/gemini Who is Lord Ram?</code>"
        )
    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    result = await ask_gemini(query)
    await message.reply_text(result, quote=True)


@bot.on_message(filters.command("blackbox"))
async def blackbox_cmd(_, message: Message):
    query = await _get_query(message)
    if not query:
        return await message.reply_text(
            "Example:\n<code>/blackbox write a flask hello world</code>"
        )
    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    result = await ask_blackbox(query)
    await message.reply_text(result, quote=True)
