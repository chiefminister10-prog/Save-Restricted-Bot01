<div align="center">

<img src="assets/banner.gif" alt="KMJ TIPS - Save Restricted Content Bot" width="100%">

<br>

<a href="https://t.me/kmjtrick">
  <img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=700&size=24&pause=900&color=6FD6FF&center=true&vCenter=true&random=false&width=760&height=70&lines=%E2%9A%A1+KMJ+TIPS+Save+Restricted+Content+Bot;+%F0%9F%94%90+Restricted+Content?+Consider+It+Saved.;%F0%9F%9A%80+Fast+%E2%80%A2+Secure+%E2%80%A2+Reliable;%F0%9F%93%A2+Join+%40kmjtrick+For+Updates" alt="Typing SVG">
</a>

<br>

[![Telegram Channel](https://img.shields.io/badge/Telegram-@kmjtrick-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/kmjtrick)
[![Owner](https://img.shields.io/badge/Owner-@ZB_EXPLOIT-8B5CF6?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/ZB_EXPLOIT)
[![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MongoDB](https://img.shields.io/badge/Database-MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://mongodb.com)

<img src="assets/divider.gif" alt="divider" width="60%">

</div>

## 🤖 About The Bot

**KMJ TIPS Save Restricted Bot** — ek Telegram bot jo **restricted content** ko uske post link se save karta hai. Ye bot **two modes** me kaam karta hai:

- 🔐 **Login System** — har user apna Telegram account `/login` se connect karta hai aur restricted content directly apne chat me save karta hai
- 👤 **Session Mode** — aapka ek fixed Telegram session sab users ke liye content save karta hai

> ⚠️ Note: Is repo me bug fixes bhi included hain — session mode, login flow, invite-link join aur memory leaks sab fix kiye gaye hain.

## ✨ Features

- 🔓 **Public & Private Chats** — dono ka restricted content save karo
- 🤖 **Bot Chats** — bot ke messages bhi save ho sakte hain (`t.me/b/` links)
- 📦 **Multi Posts** — ek hi link se range save karo (`1001-1010`)
- 🎬 **All Media Types** — Video, Document, Photo, Audio, Voice, Animation, Sticker, Text
- 📤 **Channel Upload** — sab downloads apne channel me auto-upload (optional)
- 🗄️ **MongoDB Support** — users aur sessions database me store
- 📢 **Broadcast** — admin sab users ko message bhej sakta hai
- ⚙️ **Anti-Flood** — configurable waiting time se account ban se bachav

<div align="center">
<img src="assets/divider.gif" alt="divider" width="60%">
</div>

## 🚀 Deployment

<div align="center">

**Ek click me deploy karo — ya apne server par manually chalao** 👇

<br>

[![Deploy on Koyeb](https://img.shields.io/badge/Deploy%20On-KOYEB-121C2D?style=for-the-badge&logo=koyeb&logoColor=white)](https://app.koyeb.com)
[![Deploy on Railway](https://img.shields.io/badge/Deploy%20On-RAILWAY-0B0D11?style=for-the-badge&logo=railway&logoColor=white)](https://railway.app)
[![Deploy on Render](https://img.shields.io/badge/Deploy%20On-RENDER-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://render.com)
[![Deploy on Heroku](https://img.shields.io/badge/Deploy%20On-HEROKU-430098?style=for-the-badge&logo=heroku&logoColor=white)](https://heroku.com)

</div>

### ⚙️ Environment Variables

<details open>
<summary><b>🔧 Sab variables ki list (click to collapse)</b></summary>

| Variable | Description | Required |
|----------|-------------|----------|
| `API_ID` | [my.telegram.org](https://my.telegram.org) se API ID | ✅ |
| `API_HASH` | [my.telegram.org](https://my.telegram.org) se API Hash | ✅ |
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) se Bot Token | ✅ |
| `DB_URI` | [MongoDB](https://mongodb.com) ka connection string | ✅ |
| `ADMINS` | Aapki Telegram numeric user ID (broadcast ke liye) | ⚠️ |
| `LOGIN_SYSTEM` | `True` = users khud `/login` karein • `False` = session mode | ❌ Default: `True` |
| `STRING_SESSION` | Sirf `LOGIN_SYSTEM=False` par — aapka Pyrogram session string | ❌ |
| `CHANNEL_ID` | Upload channel ki numeric ID (`-100...`) ya `@username` | ❌ |
| `DB_NAME` | MongoDB database ka naam | ❌ Default: `kmjtipsbot` |
| `WAITING_TIME` | Har message ke beech wait (seconds) — flood se bachav | ❌ Default: `10` |
| `ERROR_MESSAGE` | Errors users ko dikhane hain ya nahi (`True`/`False`) | ❌ Default: `True` |

</details>

### 💻 VPS / Local Run

```bash
git clone <your-repo-url> && cd <your-repo-folder>
pip3 install -r requirements.txt

# env vars set karo (ya .env file banao)
export API_ID="12345"
export API_HASH="your_api_hash"
export BOT_TOKEN="your_bot_token"
export DB_URI="your_mongodb_uri"
export ADMINS="your_telegram_id"

python3 bot.py
```

<div align="center">
<img src="assets/divider.gif" alt="divider" width="60%">
</div>

## 📱 Bot Commands

| Command | Kya Karta Hai |
|---------|---------------|
| `/start` | Bot start karo / check karo |
| `/login` | Apna Telegram account connect karo |
| `/logout` | Apna session remove karo |
| `/help` | Bot kaise use karein — full guide |
| `/cancel` | Chalti hui batch task cancel karo |
| `/broadcast` | (Admin) Sab users ko message bhejo |

## 📖 How To Use

**FOR PUBLIC CHATS** — bas post ka link bhejo

**FOR PRIVATE CHATS** — pehle us chat ka invite link bhejo, fir post link

**FOR BOT CHATS** — `https://t.me/b/botusername/4321` format me link bhejo

**MULTI POSTS** — range ke saath bhejo → `https://t.me/xxxx/1001-1010`

<div align="center">
<img src="assets/divider.gif" alt="divider" width="60%">
</div>

## 📞 Connect With Us

<div align="center">

<br>

[![Telegram Channel](https://img.shields.io/badge/Join%20Channel-@kmjtrick-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/kmjtrick)
[![Contact Owner](https://img.shields.io/badge/Contact%20Owner-@ZB_EXPLOIT-C0A6FF?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/ZB_EXPLOIT)

<br>

### Made With ❤️ By **KMJ TIPS**

<a href="https://t.me/kmjtrick">
  <img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=700&size=20&pause=800&color=C0A6FF&center=true&vCenter=true&random=false&width=520&height=55&lines=%F0%9F%92%AB+Made+By+Kmj+Tips;%F0%9F%91%91+Owner+%3A+@ZB_EXPLOIT;%F0%9F%93%A2+Channel+%3A+@kmjtrick" alt="Made By Kmj Tips">
</a>

<br><br>

**⭐ Repo useful laga to Star dena mat bhoolna!**

</div>
