# 🤖 contentTypesBot

**contentTypesBot** — Python va Aiogram 3 yordamida yaratilgan Telegram bot. Loyiha Telegram botlarida turli xil kontent turlari (`Message Content Types`), filtrlar, FSM, middleware va boshqa imkoniyatlar bilan ishlashni o‘rganish uchun ishlab chiqilgan.

## 🛠 Technologies

- Python 3.14
- Aiogram 3
- Telegram Bot API
- Docker
- Docker Compose
- FSM (Finite State Machine)
- Magic Filters
- Regular Expressions (Regex)

## 📂 Project Structure

```text
commandsBot/
│
├── app.py
├── loader.py
├── states/
│   ├── __init__.py
│   └── registerStatesGroup.py
│
├── data/
│   ├── __init__.py
│   └── config.py
│
├── filters/
│   ├── __init__.py
│   ├── admins_callback.py
│   ├── admins_message.py
│   ├── groups_callback.py
│   ├── groups_message.py
│   ├── private_callback.py
│   ├── private_message.py
│   └── subscribe_filter.py
│
├── handlers/
│   ├── __init__.py
│   ├── channels/
│   ├── groups/
│   └── users/
│       ├── cashTags.py
│       ├── contentFilter.py
│       ├── echo.py
│       ├── hashTags.py
│       ├── help.py
│       ├── regexHandler.py
│       ├── register.py
│       ├── start.py
│       └── userFilter.py
│
├── keyboards/
│   ├── default/
│   └── inline/
│       └── phoneMarkup.py
│
├── middlewares/
│   ├── __init__.py
│   ├── check_subscribe.py
│   └── throttling.py
│
├── utils/
│   ├── db_api/
│   ├── misc/
│   │   ├── logging.py
│   │   └── throttling.py
│   ├── notify_admins.py
│   └── set_bot_commands.py
│
├── photos/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 📌 Features

- Telegram message content types bilan ishlash.
- Text va Regex filtering.
- Magic Filters.
- User ID bo‘yicha filtrlash.
- FSM orqali foydalanuvchilarni ro‘yxatdan o‘tkazish.
- Telefon raqamini Telegram Contact orqali qabul qilish.
- Rasmlarni Document sifatida qabul qilish va yuklab olish.
- Custom filters.
- Middleware.
- Subscribe checking.
- Throttling.
- Docker orqali ishga tushirish.

## ⚙️ Installation

### 1. Repository'ni yuklab olish

```bash
cd ~/projects/mukammal-telegram-botlar/commandsBot
```

### 2. Virtual environment yaratish

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

### 3. Dependencies o‘rnatish

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Environment variables

Bot tokenini `data/config.py` konfiguratsiyasida ishlatiladigan usulga muvofiq sozlang.

Tokenni kodga to‘g‘ridan-to‘g‘ri yozish o‘rniga `.env` orqali saqlash tavsiya etiladi.

Masalan:

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
```

### 5. Botni ishga tushirish

```bash
python app.py
```

## 🐳 Docker

Loyihani Docker orqali ishga tushirish uchun Docker va Docker Compose o‘rnatilgan bo‘lishi kerak.

### Build va Run

```bash
docker compose up -d --build
```

### Container holatini tekshirish

```bash
docker compose ps
```

### Loglarni ko‘rish

```bash
docker compose logs -f bot
```

### Container'ni to‘xtatish

```bash
docker compose down
```

### Qayta build qilish

```bash
docker compose up -d --build
```

## 📁 Downloaded Files

Bot tomonidan yuklab olingan rasmlar `photos/` papkasida saqlanadi.

Docker container qayta yaratilganda rasmlar yo‘qolmasligi uchun `docker-compose.yml` faylida volume ishlatish tavsiya etiladi:

```yaml
services:
  bot:
    volumes:
      - ./photos:/app/photos
```

## 🔐 Security

- Bot tokenini GitHub'ga yuklamang.
- `.env` faylini `.gitignore` orqali istisno qiling.
- Maxfiy ma'lumotlarni environment variables orqali boshqaring.
- Foydalanuvchi yuborgan fayllarning MIME type va hajmini tekshiring.

## 👨‍💻 Author

**Ilhomjon**

Python Backend Developer

## 📄 License

This project is created for educational and development purposes.