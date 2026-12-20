import asyncio
import importlib
import os
import sys
import threading

from flask import Flask
from pyrogram import idle
from pyrogram.types import BotCommand

import config
from bot import bot, LOGGER
from bot.modules import ALL_MODULES
from bot.modules.clone import restart_all_clones
from bot.userbot.userbot import userbot


async def main():
    if not config.BOT_TOKEN or not config.API_ID or not config.API_HASH:
        LOGGER.error("BOT_TOKEN, API_ID and API_HASH are required")
        sys.exit(1)
    if not config.MONGO_URL:
        LOGGER.error("MONGO_URL is required")
        sys.exit(1)

    try:
        await bot.start()
    except Exception as e:
        LOGGER.error(f"Failed to start bot: {e}")
        sys.exit(1)

    if config.OWNER_ID:
        try:
            await bot.send_message(config.OWNER_ID, f"<b>{bot.mention}</b> is online ✅")
        except Exception:
            LOGGER.info("Could not message owner – open the bot in private first.")

    for mod in ALL_MODULES:
        try:
            importlib.import_module(f"bot.modules.{mod}")
            LOGGER.info(f"Loaded module: {mod}")
        except Exception as e:
            LOGGER.error(f"Failed to load {mod}: {e}")

    try:
        await restart_all_clones()
    except Exception as e:
        LOGGER.error(f"Clone restore error: {e}")

    if config.STRING_SESSION:
        try:
            await userbot.start()
            if config.OWNER_ID:
                await bot.send_message(config.OWNER_ID, "ID-Chatbot started 💕")
        except Exception as e:
            LOGGER.error(f"ID-Chatbot error: {e}")

    try:
        await bot.set_bot_commands(
            [
                BotCommand("start", "Start the bot"),
                BotCommand("help", "Help menu"),
                BotCommand("ping", "Check latency & stats"),
                BotCommand("ai", "Ask AI"),
                BotCommand("gemini", "Gemini AI"),
                BotCommand("shipping", "Couple of the day"),
                BotCommand("afk", "Set AFK status"),
                BotCommand("chatbot", "Enable/disable chatbot"),
                BotCommand("lang", "Set reply language"),
            ]
        )
    except Exception as e:
        LOGGER.error(f"set_bot_commands: {e}")

    LOGGER.info(f"@{bot.username} is running.")
    await idle()
    await bot.stop()
    await userbot.stop()


# Health server for Railway / Render (uses $PORT)
app = Flask(__name__)


@app.route("/")
def home():
    return "Yashika Chat Bot is running ✅", 200


@app.route("/health")
def health():
    return {"status": "ok"}, 200


def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)


if __name__ == "__main__":
    try:
        import uvloop

        uvloop.install()
    except ImportError:
        pass

    threading.Thread(target=run_flask, daemon=True).start()
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        LOGGER.info("Shutting down...")
