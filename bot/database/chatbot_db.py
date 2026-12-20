from bot import db

# Learning chatbot replies
chatai = db.WordDb
# Per-chat language
lang_db = db.ChatLang
# Chatbot on/off status per chat
status_db = db.ChatBotStatus
# AFK
afk_db = db.AfkUsers
# Bans
ban_db = db.BannedUsers
# Clone bots
clone_db = db.CloneBots
clone_owner_db = db.CloneOwners


# ---------- Chatbot Learning ----------
async def save_reply(word: str, text, check: str = "none"):
    data = {"word": word, "text": text, "check": check}
    if not await chatai.find_one(data):
        await chatai.insert_one(data)
        return True
    return False


async def get_random_reply(word: str = None):
    if word:
        cursor = chatai.find({"word": word})
        replies = await cursor.to_list(length=50)
        if replies:
            import random
            return random.choice(replies)
    # fallback: any random reply
    pipeline = [{"$sample": {"size": 1}}]
    result = await chatai.aggregate(pipeline).to_list(length=1)
    return result[0] if result else None


async def load_all_replies():
    return await chatai.find({}).to_list(length=None)


# ---------- Language ----------
async def set_chat_lang(chat_id: int, language: str):
    await lang_db.update_one(
        {"chat_id": chat_id},
        {"$set": {"language": language}},
        upsert=True,
    )


async def get_chat_lang(chat_id: int) -> str:
    doc = await lang_db.find_one({"chat_id": chat_id})
    return doc.get("language", "en") if doc else "en"


# ---------- Status ----------
async def set_chatbot_status(chat_id: int, status: str):
    await status_db.update_one(
        {"chat_id": chat_id},
        {"$set": {"status": status}},
        upsert=True,
    )


async def get_chatbot_status(chat_id: int) -> str:
    doc = await status_db.find_one({"chat_id": chat_id})
    return doc.get("status", "enabled") if doc else "enabled"


# ---------- AFK ----------
async def set_afk(user_id: int, reason: str = ""):
    await afk_db.update_one(
        {"user_id": user_id},
        {"$set": {"reason": reason, "time": __import__("time").time()}},
        upsert=True,
    )


async def remove_afk(user_id: int):
    await afk_db.delete_one({"user_id": user_id})


async def get_afk(user_id: int):
    return await afk_db.find_one({"user_id": user_id})


# ---------- Ban ----------
async def ban_user(user_id: int, reason: str = ""):
    await ban_db.update_one(
        {"user_id": user_id},
        {"$set": {"reason": reason}},
        upsert=True,
    )


async def unban_user(user_id: int):
    await ban_db.delete_one({"user_id": user_id})


async def is_banned(user_id: int) -> bool:
    return bool(await ban_db.find_one({"user_id": user_id}))


# ---------- Clone ----------
async def save_clone(details: dict):
    await clone_db.update_one(
        {"bot_id": details["bot_id"]},
        {"$set": details},
        upsert=True,
    )


async def delete_clone(bot_id: int):
    await clone_db.delete_one({"bot_id": bot_id})
    await clone_owner_db.delete_one({"bot_id": bot_id})


async def get_all_clones():
    return await clone_db.find({}).to_list(length=None)


async def save_clone_owner(bot_id: int, user_id: int):
    await clone_owner_db.update_one(
        {"bot_id": bot_id},
        {"$set": {"user_id": user_id}},
        upsert=True,
    )


async def get_clone_owner(bot_id: int):
    doc = await clone_owner_db.find_one({"bot_id": bot_id})
    return doc["user_id"] if doc else None
