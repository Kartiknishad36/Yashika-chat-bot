import logging
from pyrogram import Client, filters
from pyrogram.types import Message, BotCommand
from pyrogram.errors import AccessTokenInvalid, AccessTokenExpired

from bot import bot, LOGGER, CLONE_OWNERS
from bot.database import save_clone, delete_clone, get_all_clones, save_clone_owner, get_clone_owner
import config

CLONES: set = set()
_active_clients: dict = {}  # bot_id -> Client


async def start_clone_client(token: str, bot_id: int):
    """Start a cloned bot client with plugins."""
    try:
        client = Client(
            name=f"clone_{bot_id}",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=token,
            in_memory=True,
            plugins=dict(root="plugins"),
        )
        await client.start()
        _active_clients[bot_id] = client
        CLONES.add(bot_id)
        LOGGER.info(f"Clone started: {bot_id}")
        return client
    except Exception as e:
        LOGGER.error(f"Failed to start clone {bot_id}: {e}")
        return None


async def restart_all_clones():
    """Called on boot to restore previously cloned bots."""
    clones = await get_all_clones()
    for c in clones:
        token = c.get("token")
        bot_id = c.get("bot_id")
        if token and bot_id:
            await start_clone_client(token, bot_id)
            owner = await get_clone_owner(bot_id)
            if owner:
                CLONE_OWNERS[bot_id] = owner
    LOGGER.info(f"Restored {len(CLONES)} clone(s)")


@bot.on_message(filters.command(["clone", "host", "deploy"]))
async def clone_cmd(_, message: Message):
    if len(message.command) < 2:
        return await message.reply_text(
            "Provide bot token from @BotFather.\n"
            "Example: <code>/clone 123456:ABC-DEF...</code>"
        )

    token = message.text.split(None, 1)[1].strip()
    status = await message.reply_text("⏳ Checking token...")

    try:
        temp = Client(
            name="temp_clone_check",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=token,
            in_memory=True,
        )
        await temp.start()
        me = await temp.get_me()
        bot_id = me.id
        username = me.username
        name = me.first_name or "Clone"
        await temp.stop()
    except (AccessTokenInvalid, AccessTokenExpired):
        return await status.edit_text("❌ Invalid or expired bot token.")
    except Exception as e:
        clones = await get_all_clones()
        if any(c.get("token") == token for c in clones):
            return await status.edit_text("This bot is already cloned.")
        return await status.edit_text(f"❌ Error: {e}")

    await status.edit_text("🔄 Cloning...")

    details = {
        "bot_id": bot_id,
        "user_id": message.from_user.id,
        "name": name,
        "token": token,
        "username": username,
    }
    await save_clone(details)
    await save_clone_owner(bot_id, message.from_user.id)
    CLONE_OWNERS[bot_id] = message.from_user.id

    client = await start_clone_client(token, bot_id)
    if not client:
        return await status.edit_text("❌ Failed to start the cloned bot.")

    try:
        await client.set_bot_commands(
            [
                BotCommand("start", "Start the bot"),
                BotCommand("help", "Help menu"),
                BotCommand("ping", "Check if alive"),
                BotCommand("shipping", "Couples of the day"),
            ]
        )
    except Exception:
        pass

    if config.OWNER_ID:
        try:
            await bot.send_message(
                config.OWNER_ID,
                f"<b>New Clone</b>\n@{username} ({bot_id})\nBy: {message.from_user.mention}",
            )
        except Exception:
            pass

    await status.edit_text(
        f"✅ Bot <b>@{username}</b> cloned and started!\n\n"
        f"Remove: <code>/delclone</code>\n"
        f"List: <code>/cloned</code>"
    )


@bot.on_message(filters.command("cloned"))
async def list_clones(_, message: Message):
    clones = await get_all_clones()
    if not clones:
        return await message.reply_text("No bots cloned yet.")
    text = f"<b>Total Clones:</b> {len(clones)}\n\n"
    for c in clones:
        text += (
            f"• <b>{c.get('name')}</b> – @{c.get('username')}\n"
            f"  ID: <code>{c.get('bot_id')}</code>\n\n"
        )
    await message.reply_text(text)


@bot.on_message(filters.command("delclone"))
async def del_clone(_, message: Message):
    user_id = message.from_user.id
    clones = await get_all_clones()
    mine = [c for c in clones if c.get("user_id") == user_id or CLONE_OWNERS.get(c.get("bot_id")) == user_id]

    if not mine and user_id not in config.SUDOERS:
        return await message.reply_text("You don't have any cloned bots.")

    if len(message.command) > 1 and user_id in config.SUDOERS:
        try:
            target_id = int(message.command[1])
        except ValueError:
            return await message.reply_text("Invalid bot ID.")
    elif mine:
        target_id = mine[0]["bot_id"]
    else:
        return await message.reply_text("No clone found to delete.")

    client = _active_clients.pop(target_id, None)
    if client:
        try:
            await client.stop()
        except Exception:
            pass
    CLONES.discard(target_id)
    CLONE_OWNERS.pop(target_id, None)
    await delete_clone(target_id)
    await message.reply_text(f"✅ Clone <code>{target_id}</code> removed.")
