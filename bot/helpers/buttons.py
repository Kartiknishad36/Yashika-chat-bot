from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import config


def start_keyboard(bot_username: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "➕ Add me to Group",
                    url=f"https://t.me/{bot_username}?startgroup=true",
                )
            ],
            [
                InlineKeyboardButton("👑 Owner", user_id=config.OWNER_ID),
                InlineKeyboardButton("💬 Support", url=f"https://t.me/{config.SUPPORT_GRP}"),
            ],
            [
                InlineKeyboardButton("✨ Features", callback_data="help_menu"),
                InlineKeyboardButton("ℹ️ About", callback_data="about"),
            ],
        ]
    )


def help_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🤖 AI Chat", callback_data="help_ai"),
                InlineKeyboardButton("💬 Chatbot", callback_data="help_chatbot"),
            ],
            [
                InlineKeyboardButton("🛠 Tools", callback_data="help_tools"),
                InlineKeyboardButton("⚙️ Admin", callback_data="help_admin"),
            ],
            [
                InlineKeyboardButton("⬅️ Back", callback_data="back_start"),
                InlineKeyboardButton("❌ Close", callback_data="close"),
            ],
        ]
    )


def back_close() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("⬅️ Back", callback_data="help_menu"),
                InlineKeyboardButton("❌ Close", callback_data="close"),
            ]
        ]
    )


def close_only() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("❌ Close", callback_data="close")]]
    )


HELP_TEXT = {
    "ai": (
        "<b>🤖 AI Commands</b>\n\n"
        "/ai or /chatgpt [query] – Ask AI\n"
        "/gemini [query] – Gemini AI\n"
        "/bard [query] – Bard style AI\n"
        "/blackbox [query] – Code helper AI"
    ),
    "chatbot": (
        "<b>💬 Chatbot</b>\n\n"
        "Bot automatically learns from chats.\n"
        "Reply to bot messages to teach it.\n\n"
        "/chatbot on|off – Enable/disable in group\n"
        "/lang [code] – Set reply language (en, hi, etc.)"
    ),
    "tools": (
        "<b>🛠 Tools</b>\n\n"
        "/ping – Check bot status\n"
        "/id – Get user/chat ID\n"
        "/afk [reason] – Set AFK\n"
        "/shipping – Random couples of the day\n"
        "/telegraph – Upload text/media to Telegraph"
    ),
    "admin": (
        "<b>⚙️ Admin Commands</b>\n\n"
        "/ban [reply/id] – Ban user from bot\n"
        "/unban [id] – Unban user\n"
        "/clone [token] – Clone this bot\n"
        "/cloned – List cloned bots\n"
        "/delclone – Remove your clone\n"
        "/restart – Restart bot (owner)"
    ),
}

ABOUT_TEXT = (
    "<b>💫 ShizuChat V3</b>\n\n"
    "Clean, fast & lag-free Telegram AI Chatbot.\n\n"
    "• Learning chatbot\n"
    "• AI (Gemini / ChatGPT style)\n"
    "• ID-Chatbot support\n"
    "• Clone system\n"
    "• AFK, Ban, Couples & more\n\n"
    f"Owner: @{config.OWNER_USERNAME}"
)
