<div align="center">

# 🌸 Yashika Chat Bot (ShizuChat V3)

### Own Telegram AI + Learning Chatbot · Built for Yashika

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=FF69B4&center=true&vCenter=true&multiline=true&repeat=true&width=520&height=80&lines=Yashika+User+Bot+%C2%B7+AI+Chat;Auto+Chatbot+%2B+Learning;Clone+%C2%B7+Fun+%C2%B7+AFK" alt="typing" />

<br/>

<!-- Yashika User Bot Photo / Avatar -->
<img src="https://avatars.githubusercontent.com/u/164469009?v=4" alt="Yashika User Bot" width="180" style="border-radius: 50%; border: 4px solid #FF69B4;"/>

<br/><br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pyrogram](https://img.shields.io/badge/Pyrogram-2.x-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-Required-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Railway](https://img.shields.io/badge/Railway-Ready-0B0D0E?style=for-the-badge&logo=railway&logoColor=white)
![License](https://img.shields.io/badge/License-Other-FF2D55?style=for-the-badge)

[![GitHub stars](https://img.shields.io/github/stars/Kartiknishad36/Yashika-chat-bot?style=social)](https://github.com/Kartiknishad36/Yashika-chat-bot)
[![GitHub forks](https://img.shields.io/github/forks/Kartiknishad36/Yashika-chat-bot?style=social)](https://github.com/Kartiknishad36/Yashika-chat-bot)
[![GitHub issues](https://img.shields.io/github/issues/Kartiknishad36/Yashika-chat-bot?style=social)](https://github.com/Kartiknishad36/Yashika-chat-bot/issues)

---

### 🚀 One-Click Deploy (All Buttons)

| Platform | Button / Link |
|:--------:|:-------------|
| **Railway** | [![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new) · [railway.app](https://railway.app) |
| **Render** | [![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy) · [dashboard.render.com](https://dashboard.render.com/) |
| **Heroku** | [![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/Kartiknishad36/Yashika-chat-bot) · [dashboard.heroku.com](https://dashboard.heroku.com/) |
| **Koyeb** | [![Deploy to Koyeb](https://www.koyeb.com/static/images/deploy/button.svg)](https://app.koyeb.com/deploy) · [app.koyeb.com](https://app.koyeb.com/) |
| **Fly.io** | [fly.io/docs](https://fly.io/docs/hands-on/launch-app/) · [fly.io/dashboard](https://fly.io/dashboard) |
| **Docker** | `docker build -t yashika-bot . && docker run -d --env-file .env -p 8080:8080 yashika-bot` |
| **VPS** | Any Python 24/7 host (screen / systemd / tmux) |
| **Replit** | [replit.com](https://replit.com/) · Import this GitHub repo |
| **GitHub Codespaces** | [github.com/codespaces](https://github.com/codespaces) |

> **Best for this bot:** **Railway** · **Render (Background Worker)** · **Koyeb** · **VPS**  
> Needs always-on worker (not serverless).

</div>

---

## ✨ Features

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

## 🚂 Railway deploy (recommended)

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

## 💻 Local run

```bash
git clone https://github.com/Kartiknishad36/Yashika-chat-bot.git
cd Yashika-chat-bot
cp .env.example .env
# edit .env

pip install -U -r requirements.txt
python -m bot
```

## 🐳 Docker

```bash
docker build -t yashika-bot .
docker run -d --env-file .env -p 8080:8080 --name yashika yashika-bot
```

---

## 📁 Structure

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

## 🛠 Commands

- `/start` `/help` `/ping` `/id`
- `/ai` `/gemini` `/blackbox`
- `/chatbot on|off` `/lang <code>`
- `/afk` `/shipping`
- `/clone` `/cloned` `/delclone` (sudo)
- `/ban` `/unban` `/restart` (owner/sudo)

Keep tokens private. Never commit `.env`.

---

<div align="center">

### 🌸 Yashika User Bot · Ready to Deploy

<img src="https://img.shields.io/badge/Status-Online%20Ready-00C853?style=for-the-badge" />
<img src="https://img.shields.io/badge/AI-ChatGPT%20%7C%20Gemini%20%7C%20Bard-7C4DFF?style=for-the-badge" />
<img src="https://img.shields.io/badge/Clone-Bot%20Support-FF6D00?style=for-the-badge" />

**Star ⭐ the repo if it helps you**

</div>
