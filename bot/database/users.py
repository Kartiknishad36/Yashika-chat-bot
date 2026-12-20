from bot import db

users_col = db.users
chats_col = db.chats


async def add_served_user(user_id: int):
    if not await users_col.find_one({"user_id": user_id}):
        await users_col.insert_one({"user_id": user_id})


async def get_served_users() -> list:
    return [doc["user_id"] async for doc in users_col.find({})]


async def add_served_chat(chat_id: int):
    if not await chats_col.find_one({"chat_id": chat_id}):
        await chats_col.insert_one({"chat_id": chat_id})


async def get_served_chats() -> list:
    return [doc["chat_id"] async for doc in chats_col.find({})]


async def remove_served_chat(chat_id: int):
    await chats_col.delete_one({"chat_id": chat_id})
