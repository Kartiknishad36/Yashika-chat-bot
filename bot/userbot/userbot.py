"""
Optional ID-Chatbot (user account) support.
Requires STRING_SESSION in .env
"""
import logging
from pyrogram import Client
import config

LOGGER = logging.getLogger("ShizuChat.Userbot")


class Userbot:
    def __init__(self):
        self.client = None
        if config.STRING_SESSION:
            self.client = Client(
                name="id_chatbot",
                api_id=config.API_ID,
                api_hash=config.API_HASH,
                session_string=config.STRING_SESSION,
                in_memory=True,
            )

    async def start(self):
        if not self.client:
            LOGGER.info("No STRING_SESSION – ID-Chatbot disabled.")
            return
        try:
            await self.client.start()
            me = self.client.me
            LOGGER.info(f"ID-Chatbot started as {me.first_name} ({me.id})")
        except Exception as e:
            LOGGER.error(f"ID-Chatbot failed to start: {e}")
            self.client = None

    async def stop(self):
        if self.client:
            try:
                await self.client.stop()
            except Exception:
                pass


userbot = Userbot()
