import time
import psutil
import random
from pyrogram import filters
from pyrogram.types import Message, CallbackQuery
from pyrogram.enums import ChatType

from bot import bot, boot_time, get_readable_time, LOGGER
from bot.database import add_served_user, add_served_chat, get_served_users, get_served_chats
from bot.helpers.buttons import (
    start_keyboard, help_keyboard, back_close, close_only,
    HELP_TEXT, ABOUT_TEXT,
)
import config

START_TEXT = (
    "<b>Hey {mention} 👋</b>\n\n"
    "I'm <b>ShizuChat V3</b> – a fast AI & learning chatbot.\n\n"
    "• Chat with me in groups or private\n"
    "• Use /ai for AI answers\n"
    "• Teach me by replying to my messages\n\n"
    "Tap <b>Features</b> to see all commands."
)


@bot.on_message(filters.command("start") & filters.private)
async def start_private(_, message: Message):
    await add_served_user(message.from_user.id)
    await message.reply_text(
        START_TEXT.format(mention=message.from_user.mention),
        reply_markup=start_keyboard(bot.username),
        disable_web_page_preview=True,
    )


@bot.on_message(filters.command("start") & filters.group)
async def start_group(_, message: Message):
    await add_served_chat(message.chat.id)
    await message.reply_text(
        f"<b>Thanks for adding me in {message.chat.title}!</b>\n"
        "Use /chatbot on to enable auto replies.\n"
        "Use /lang hi to set Hindi replies.",
        reply_markup=close_only(),
    )


@bot.on_message(filters.command(["help", "cmds"]))
async def help_cmd(_, message: Message):
    await message.reply_text(
        "<b>✨ Help Menu</b>\n\nChoose a category:",
        reply_markup=help_keyboard(),
    )


@bot.on_message(filters.command("ping"))
async def ping_cmd(_, message: Message):
    start = time.time()
    msg = await message.reply_text("🏓 Pinging...")
    end = time.time()
    uptime = get_readable_time(int(time.time() - boot_time))
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    try:
        users = len(await get_served_users())
        chats = len(await get_served_chats())
    except Exception:
        users, chats = "?", "?"

    await msg.edit_text(
        f"<b>🏓 Pong!</b>\n\n"
        f"⏱ Response: <code>{round((end - start) * 1000)}ms</code>\n"
        f"⏰ Uptime: <code>{uptime}</code>\n"
        f"💻 CPU: <code>{cpu}%</code> | RAM: <code>{ram}%</code>\n"
        f"👤 Users: <code>{users}</code> | 💬 Chats: <code>{chats}</code>",
        reply_markup=close_only(),
    )


@bot.on_message(filters.command("id"))
async def id_cmd(_, message: Message):
    if message.reply_to_message:
        user = message.reply_to_message.from_user
        await message.reply_text(
            f"<b>User:</b> {user.mention}\n"
            f"<b>User ID:</b> <code>{user.id}</code>\n"
            f"<b>Chat ID:</b> <code>{message.chat.id}</code>"
        )
    else:
        await message.reply_text(
            f"<b>Your ID:</b> <code>{message.from_user.id}</code>\n"
            f"<b>Chat ID:</b> <code>{message.chat.id}</code>"
        )


@bot.on_callback_query(filters.regex("^help_menu$"))
async def cb_help(_, query: CallbackQuery):
    await query.message.edit_text(
        "<b>✨ Help Menu</b>\n\nChoose a category:",
        reply_markup=help_keyboard(),
    )


@bot.on_callback_query(filters.regex("^help_(ai|chatbot|tools|admin)$"))
async def cb_help_section(_, query: CallbackQuery):
    section = query.data.split("_")[1]
    await query.message.edit_text(
        HELP_TEXT.get(section, "Not found."),
        reply_markup=back_close(),
    )


@bot.on_callback_query(filters.regex("^about$"))
async def cb_about(_, query: CallbackQuery):
    await query.message.edit_text(ABOUT_TEXT, reply_markup=back_close())


@bot.on_callback_query(filters.regex("^back_start$"))
async def cb_back_start(_, query: CallbackQuery):
    await query.message.edit_text(
        START_TEXT.format(mention=query.from_user.mention),
        reply_markup=start_keyboard(bot.username),
        disable_web_page_preview=True,
    )


@bot.on_callback_query(filters.regex("^close$"))
async def cb_close(_, query: CallbackQuery):
    await query.message.delete()
