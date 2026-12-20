from os import getenv
from dotenv import load_dotenv
from pyrogram import filters

load_dotenv()

# Telegram API
API_ID = int(getenv("API_ID", "0"))
API_HASH = getenv("API_HASH", "")
BOT_TOKEN = getenv("BOT_TOKEN", "")

# Database
MONGO_URL = getenv("MONGO_URL", "")
DB_NAME = getenv("DB_NAME", "shizuDB")

# Owner
OWNER_ID = int(getenv("OWNER_ID", "0"))
OWNER_USERNAME = getenv("OWNER_USERNAME", "owner")

# Optional
STRING_SESSION = getenv("STRING_SESSION", None)
SUPPORT_GRP = getenv("SUPPORT_GRP", "support")
UPDATE_CHNL = getenv("UPDATE_CHNL", "updates")
LOG_GROUP_ID = int(getenv("LOG_GROUP_ID", "0"))
TIME_ZONE = getenv("TIME_ZONE", "Asia/Kolkata")

# Sudo users
_sudo = getenv("SUDOERS", "")
SUDOERS = list(map(int, _sudo.split())) if _sudo.strip() else []
if OWNER_ID and OWNER_ID not in SUDOERS:
    SUDOERS.insert(0, OWNER_ID)

# Runtime filters
BANNED_USERS = filters.user()

# Upstream (for updates)
UPSTREAM_REPO = getenv("UPSTREAM_REPO", "")
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "main")
