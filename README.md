# Yashika Chat Bot (ShizuChat V3)

Clean Telegram **AI + Learning Chatbot** — Railway ready.

Fast · Modular · Error-handled · No hardcoded secrets

---

## Features

| Feature | How |
|--------|-----|
| Learning Chatbot | Auto-reply + learns from chats |
| AI Chat | `/ai` `/gemini` `/bard` `/blackbox` |
| ID-Chatbot | Optional `STRING_SESSION` |
| Clone bots | `/clone` `/cloned` `/delclone` |
| AFK | `/afk [reason]` |
| Couples | `/shipping` |
| Ban | `/ban` `/unban` (sudo) |
| Language | `/lang hi` / `/lang en` |
| Stats | `/ping` |

---

## Railway deploy (recommended)

### 1. MongoDB
1. Free cluster: [MongoDB Atlas](https://cloud.mongodb.com)
2. Create user + allow network access `0.0.0.0/0`
3. Copy connection string → `MONGO_URL`

### 2. Telegram
- `BOT_TOKEN` → [@BotFather](https://t.me/BotFather)
- `API_ID` + `API_HASH` → [my.telegram.org](https://my.telegram.org)
- `OWNER_ID` → your numeric Telegram user ID

### 3. Deploy on Railway
1. Open [Railway](https://railway.app) → **New Project** → **Deploy from GitHub**
2. Select repo: `Kartiknishad36/Yashika-chat-bot`
3. **Variables** tab me add karo:

| Variable | Required |
|----------|----------|
| `BOT_TOKEN` | Yes |
| `API_ID` | Yes |
| `API_HASH` | Yes |
| `OWNER_ID` | Yes |
| `MONGO_URL` | Yes |
| `OWNER_USERNAME` | Optional |
| `SUPPORT_GRP` | Optional |
| `UPDATE_CHNL` | Optional |
| `STRING_SESSION` | Optional (ID-Chatbot) |
| `SUDOERS` | Optional (space-separated IDs) |

4. Deploy → logs me `is running` dikhe to ready
5. Bot ko Telegram pe `/start` bhejo

**Note:** Railway `$PORT` pe health server automatically chalta hai (`/` aur `/health`).

---

## Local run

```bash
git clone https://github.com/Kartiknishad36/Yashika-chat-bot.git
cd Yashika-chat-bot
cp .env.example .env
# edit .env

pip install -U -r requirements.txt
python -m bot
```

## Docker

```bash
docker build -t yashika-bot .
docker run -d --env-file .env -p 8080:8080 --name yashika yashika-bot
```

---

## Structure

```
bot/
  __main__.py      # entry + Railway health server
  modules/         # commands
  database/        # MongoDB
  helpers/         # AI, buttons
  userbot/         # optional ID-Chatbot
config/
plugins/           # clone plugins
Procfile
railway.toml
Dockerfile
requirements.txt
.env.example
```

---

## Commands

- `/start` `/help` `/ping` `/id`
- `/ai` `/gemini` `/blackbox`
- `/chatbot on|off` `/lang <code>`
- `/afk` `/shipping`
- `/clone` `/cloned` `/delclone` (sudo)
- `/ban` `/unban` `/restart` (owner/sudo)

Keep tokens private. Never commit `.env`.
