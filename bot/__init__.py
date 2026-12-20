import logging
import time
from motor.motor_asyncio import AsyncIOMotorClient
from pyrogram import Client
from pyrogram.enums import ParseMode
import config

logging.basicConfig(
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
    datefmt="%d-%b-%y %H:%M:%S",
    handlers=[logging.StreamHandler()],
    level=logging.INFO,
)
logging.getLogger("pyrogram").setLevel(logging.ERROR)
logging.getLogger("pymongo").setLevel(logging.ERROR)
logging.getLogger("httpx").setLevel(logging.ERROR)

LOGGER = logging.getLogger("YashikaBot")
boot_time = time.time()

# MongoDB (serverSelectionTimeoutMS helps Railway cold start)
mongo_client = AsyncIOMotorClient(
    config.MONGO_URL,
    serverSelectionTimeoutMS=20000,
)
db = mongo_client[config.DB_NAME]

# Clone owners map: bot_id -> user_id
CLONE_OWNERS: dict = {}


class ShizuBot(Client):
    def __init__(self):
        super().__init__(
            name="YashikaBot",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=config.BOT_TOKEN,
            in_memory=True,
            parse_mode=ParseMode.HTML,
        )

    async def start(self):
        await super().start()
        self.id = self.me.id
        self.name = (self.me.first_name or "") + (
            " " + self.me.last_name if self.me.last_name else ""
        )
        self.username = self.me.username
        self.mention = self.me.mention
        LOGGER.info(f"Bot started as @{self.username} ({self.id})")

    async def stop(self):
        await super().stop()
        LOGGER.info("Bot stopped.")


bot = ShizuBot()


def get_readable_time(seconds: int) -> str:
    count = 0
    time_list = []
    suffixes = ["s", "m", "h", "d"]
    while count < 4:
        count += 1
        if count < 3:
            remainder, result = divmod(seconds, 60)
        else:
            remainder, result = divmod(seconds, 24)
        if seconds == 0 and remainder == 0:
            break
        time_list.append(int(result))
        seconds = int(remainder)
    for i in range(len(time_list)):
        time_list[i] = f"{time_list[i]}{suffixes[i]}"
    time_list.reverse()
    return ":".join(time_list) if time_list else "0s"
