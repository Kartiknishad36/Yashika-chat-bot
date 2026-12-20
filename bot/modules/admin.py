from pyrogram import filters
from pyrogram.types import Message

from bot import bot, LOGGER
from bot.database import ban_user, unban_user, is_banned
import config


def is_sudo(user_id: int) -> bool:
    return user_id in config.SUDOERS


@bot.on_message(filters.command("ban"))
async def ban_cmd(_, message: Message):
    if not is_sudo(message.from_user.id):
        return await message.reply_text("Only sudo users can use this.")

    target = None
    reason = ""
    if message.reply_to_message and message.reply_to_message.from_user:
        target = message.reply_to_message.from_user.id
        if len(message.command) > 1:
            reason = message.text.split(None, 1)[1]
    elif len(message.command) > 1:
        try:
            target = int(message.command[1])
            if len(message.command) > 2:
                reason = " ".join(message.command[2:])
        except ValueError:
            return await message.reply_text("Provide a valid user ID or reply to a user.")

    if not target:
        return await message.reply_text("Reply to a user or give user ID.\nExample: <code>/ban 123456</code>")

    if target in config.SUDOERS:
        return await message.reply_text("Cannot ban a sudo user.")

    await ban_user(target, reason)
    await message.reply_text(f"✅ Banned <code>{target}</code>\nReason: {reason or 'None'}")


@bot.on_message(filters.command("unban"))
async def unban_cmd(_, message: Message):
    if not is_sudo(message.from_user.id):
        return await message.reply_text("Only sudo users can use this.")

    target = None
    if message.reply_to_message and message.reply_to_message.from_user:
        target = message.reply_to_message.from_user.id
    elif len(message.command) > 1:
        try:
            target = int(message.command[1])
        except ValueError:
            return await message.reply_text("Provide a valid user ID.")

    if not target:
        return await message.reply_text("Reply to a user or give user ID.")

    await unban_user(target)
    await message.reply_text(f"✅ Unbanned <code>{target}</code>")


@bot.on_message(filters.command("restart") & filters.user(config.OWNER_ID))
async def restart_cmd(_, message: Message):
    await message.reply_text("🔄 Restarting...")
    import os, sys
    os.execv(sys.executable, [sys.executable, "-m", "bot"])
