# ShizuChat V3 (Yashika Chat Bot)

Clean rewrite of Shizu-style Telegram **AI + Learning Chatbot**.

Fast, modular, error-handled, no hardcoded secrets.

## Features

| Feature | Command / How |
|--------|----------------|
| Learning Chatbot | Auto replies + learns from chats |
| AI Chat | `/ai` `/gemini` `/bard` `/blackbox` |
| ID-Chatbot | Optional `STRING_SESSION` |
| Clone bots | `/clone` `/cloned` `/delclone` |
| AFK | `/afk [reason]` |
| Couples | `/shipping` |
| Ban system | `/ban` `/unban` (sudo) |
| Language | `/lang hi` / `/lang en` |
| Stats | `/ping` |

## Deploy

### 1. Create `.env`

```bash
cp sample.env .env
# Edit .env with your values
```

Required:
- `BOT_TOKEN` – from @BotFather
- `API_ID` & `API_HASH` – from my.telegram.org
- `OWNER_ID` – your Telegram user ID
- `MONGO_URL` – free from MongoDB Atlas

Optional:
- `STRING_SESSION` – for ID-Chatbot

### 2. Install & run

```bash
pip install -U -r requirements.txt
python -m bot
```

### Docker

```bash
docker build -t yashika-chatbot .
docker run -d --env-file .env --name yashika yashika-chatbot
```

## Structure

```
bot/
  __main__.py
  modules/
  database/
  helpers/
  userbot/
config/
plugins/
requirements.txt
sample.env
Dockerfile
```

Keep your `.env` private. Never commit tokens.
