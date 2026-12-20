from os import getenv
from dotenv import load_dotenv
from pyrogram import filters

load_dotenv()


def _int(name: str, default: int = 0) -> int:
    try:
        return int(getenv(name, str(default)) or default)
    except (TypeError, ValueError):
        return default


# Telegram API
API_ID = _int("API_ID", 0)
API_HASH = getenv("API_HASH", "") or ""
BOT_TOKEN = getenv("BOT_TOKEN", "") or ""

# Database
MONGO_URL = getenv("MONGO_URL", "") or ""
DB_NAME = getenv("DB_NAME", "shizuDB") or "shizuDB"

# Owner
OWNER_ID = _int("OWNER_ID", 0)
OWNER_USERNAME = getenv("OWNER_USERNAME", "owner") or "owner"

# Optional
STRING_SESSION = getenv("STRING_SESSION") or None
if STRING_SESSION:
    STRING_SESSION = STRING_SESSION.strip() or None

SUPPORT_GRP = getenv("SUPPORT_GRP", "support") or "support"
UPDATE_CHNL = getenv("UPDATE_CHNL", "updates") or "updates"
LOG_GROUP_ID = _int("LOG_GROUP_ID", 0)
TIME_ZONE = getenv("TIME_ZONE", "Asia/Kolkata") or "Asia/Kolkata"

# Sudo users
_sudo = getenv("SUDOERS", "") or ""
SUDOERS = []
for part in _sudo.replace(",", " ").split():
    try:
        SUDOERS.append(int(part))
    except ValueError:
        pass
if OWNER_ID and OWNER_ID not in SUDOERS:
    SUDOERS.insert(0, OWNER_ID)

# Runtime filters
BANNED_USERS = filters.user()

# Upstream (optional)
UPSTREAM_REPO = getenv("UPSTREAM_REPO", "") or ""
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "main") or "main"
